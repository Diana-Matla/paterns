import pandas as pd


class PredictionService:
    def __init__(self, repository, version="v1"):
        self._pipeline, self._schema, self._meta = repository.load(version)
        self.version = version

    @property
    def schema(self):
        return self._schema

    @property
    def metadata(self):
        return self._meta

    def predict_one(self, payload: dict) -> float:
        frame = pd.DataFrame([payload])[self._schema["feature_order"]]
        return float(self._pipeline.predict(frame)[0])
