from sklearn.dummy import DummyRegressor

from src.models.base import ModelStrategy


class DummyModel(ModelStrategy):
    def build(self):
        return DummyRegressor(**self.params)
