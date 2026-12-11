import subprocess
import sys
from datetime import date

import matplotlib
import numpy as np
import pandas as pd
import sklearn
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer

from src.config import ROOT, load_config
from src.data.loader import load_data
from src.data.split import split_data
from src.evaluation.metrics import regression_metrics
from src.evaluation.plots import plot_predictions, plot_residuals
from src.features.selector import build_selector
from src.models.factory import ComponentFactory
from src.preprocessing.engineer import add_features
from src.preprocessing.preprocess import build_preprocessor
from src.repository.local import LocalModelRepository


def input_columns(features):
    order = [
        "OverallQual", "GrLivArea", "FirstFlrSF", "TotalBsmtSF", "GarageCars",
        "YearBuilt", "YrSold", "FullBath", "TotRmsAbvGrd",
    ]
    return order + features["categorical"]


def build_pipeline(config, experiment):
    models = ComponentFactory(config["models"])
    scalers = ComponentFactory(config["scalers"])
    engineer = FunctionTransformer(add_features) if experiment["derived"] else "passthrough"
    return Pipeline([
        ("engineer", engineer),
        ("preprocessor", build_preprocessor(config["features"], experiment["derived"])),
        ("selector", build_selector(experiment["k"])),
        ("scaler", scalers.create(experiment["scaler"]).build()),
        ("model", models.create(experiment["model"]).build()),
    ])


def prepare_data(config):
    data = load_data(config["data"])
    X = data[input_columns(config["features"])].copy()
    numeric = config["features"]["numeric_zero"] + config["features"]["numeric_median"]
    X[numeric] = X[numeric].astype(float)
    categorical = config["features"]["categorical"]
    X[categorical] = X[categorical].astype(object).where(X[categorical].notna(), np.nan)
    y = data[config["data"]["target"]].astype(float)
    return split_data(
        X, y,
        config["split"]["validation_size"],
        config["split"]["test_size"],
        config["random_state"],
    )


def run_experiments(config, train, validation):
    results, pipelines = [], {}
    for experiment in config["main_experiments"] + config["extra_experiments"]:
        pipeline = build_pipeline(config, experiment).fit(*train)
        pipelines[experiment["name"]] = pipeline
        results.append({
            **experiment,
            "train": regression_metrics(train[1], pipeline.predict(train[0])),
            "validation": regression_metrics(validation[1], pipeline.predict(validation[0])),
        })
    return results, pipelines


def select_best(results, metric):
    key = lambda result: result["validation"][metric]
    return max(results, key=key) if metric == "r2" else min(results, key=key)


def build_schema(config, pipeline):
    features = config["features"]
    columns = input_columns(features)
    categorical = pipeline.named_steps["preprocessor"].named_transformers_["cat"]
    frequent = categorical.named_steps["rare"].frequent_.tolist()
    neighborhoods = [name for name in frequent if name != "Other"] + ["Other"]
    return {
        "feature_order": columns,
        "feature_types": {
            name: "categorical" if name in features["categorical"] else "numeric"
            for name in columns
        },
        "categorical_values": {**features["allowed_values"], "Neighborhood": neighborhoods},
        "derived_features": features["derived"],
    }


def format_table(results):
    rows = []
    for result in results:
        rows.append({
            "Варіант": result["name"],
            "Масштабування": "—" if result["model"] == "dummy" else result["scaler"],
            "Ознак": result["k"],
            "Нові ознаки": "так" if result["derived"] else "ні",
            "MAE train": round(result["train"]["mae"]),
            "R2 train": round(result["train"]["r2"], 3),
            "MAE val": round(result["validation"]["mae"]),
            "RMSE val": round(result["validation"]["rmse"]),
            "R2 val": round(result["validation"]["r2"], 3),
        })
    return pd.DataFrame(rows).to_string(index=False)


def train_model(config=None, repository=None):
    config = config or load_config()
    repository = repository or LocalModelRepository(ROOT / config["paths"]["artifacts"])
    version = config["version"]
    train, validation, test = prepare_data(config)
    results, pipelines = run_experiments(config, train, validation)
    candidates = [result for result in results if result["derived"]]
    best = select_best(candidates, config["selection_metric"])
    pipeline = pipelines[best["name"]]
    test_prediction = pipeline.predict(test[0])
    test_metrics = regression_metrics(test[1], test_prediction)

    metadata = {
        "version": version,
        "date": date.today().isoformat(),
        "model": best["model"],
        "experiment": best["name"],
        "scaler": best["scaler"],
        "selected_features": int(pipeline[:-1].transform(train[0].head(1)).shape[1]),
        "metrics_val": best["validation"],
        "metrics_test": test_metrics,
        "sklearn_version": sklearn.__version__,
        "pandas_version": pd.__version__,
        "numpy_version": np.__version__,
        "matplotlib_version": matplotlib.__version__,
    }
    repository.save(version, pipeline, build_schema(config, pipeline), metadata)
    sample = validation[0].head(5)
    repository.save_json(version, "reference.json", {
        "input": sample.to_dict(orient="records"),
        "prediction": pipeline.predict(sample).tolist(),
    })
    repository.save_json(version, "experiments.json", results)

    docs = ROOT / config["paths"]["docs"]
    docs.mkdir(parents=True, exist_ok=True)
    plot_predictions(test[1].to_numpy(), test_prediction, docs / "predictions.png")
    plot_residuals(test[1].to_numpy(), test_prediction, docs / "residuals.png")

    print(f"train/validation/test: {len(train[0])}/{len(validation[0])}/{len(test[0])}")
    print(format_table(results))
    print(f"Обрано: {best['name']}")
    print("Тест: MAE={mae:.0f} RMSE={rmse:.0f} R2={r2:.3f}".format(**test_metrics))
    return metadata


def verify_artifacts(config=None, repository=None):
    config = config or load_config()
    repository = repository or LocalModelRepository(ROOT / config["paths"]["artifacts"])
    pipeline, schema, _ = repository.load(config["version"])
    reference = repository.load_json(config["version"], "reference.json")
    frame = pd.DataFrame(reference["input"])[schema["feature_order"]]
    if not np.allclose(pipeline.predict(frame), reference["prediction"]):
        raise SystemExit("Прогнози після завантаження не збігаються")
    print("Перевірка артефактів: прогнози для 5 об'єктів збігаються")


if __name__ == "__main__":
    if "--verify" in sys.argv:
        verify_artifacts()
    else:
        train_model()
        subprocess.run(
            [sys.executable, "-m", "src.pipeline.trainer", "--verify"], cwd=ROOT, check=True
        )
