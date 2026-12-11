from sklearn.ensemble import RandomForestRegressor

from src.models.base import ModelStrategy


class RandomForestModel(ModelStrategy):
    def build(self):
        return RandomForestRegressor(**self.params)
