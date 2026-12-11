import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


class RareCategoryGrouper(TransformerMixin, BaseEstimator):
    def __init__(self, column=0, min_share=0.01, other="Other"):
        self.column = column
        self.min_share = min_share
        self.other = other

    def fit(self, X, y=None):
        values, counts = np.unique(np.asarray(X)[:, self.column].astype(str), return_counts=True)
        self.frequent_ = values[counts / counts.sum() >= self.min_share]
        self.n_features_in_ = np.asarray(X).shape[1]
        return self

    def transform(self, X):
        result = np.array(X, dtype=object)
        column = result[:, self.column].astype(str)
        result[~np.isin(column, self.frequent_), self.column] = self.other
        return result

    def get_feature_names_out(self, input_features=None):
        return np.asarray(input_features, dtype=object)


def build_preprocessor(features, use_derived):
    median_columns = list(features["numeric_median"])
    if use_derived:
        median_columns += features["derived"]
    categorical = features["categorical"]
    zero_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="constant", fill_value=0)),
    ])
    numeric_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
    ])
    categorical_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("rare", RareCategoryGrouper(
            column=categorical.index("Neighborhood"),
            min_share=features["rare_share"],
        )),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    return ColumnTransformer([
        ("zero", zero_pipe, features["numeric_zero"]),
        ("num", numeric_pipe, median_columns),
        ("cat", categorical_pipe, categorical),
    ])
