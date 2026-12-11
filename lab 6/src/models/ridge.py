from sklearn.linear_model import Ridge

from src.models.base import ModelStrategy


class RidgeModel(ModelStrategy):
    def build(self):
        return Ridge(**self.params)
