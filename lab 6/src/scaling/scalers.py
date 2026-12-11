from abc import ABC, abstractmethod

from sklearn.preprocessing import MinMaxScaler, StandardScaler


class ScalingStrategy(ABC):
    @abstractmethod
    def build(self):
        ...


class StandardScaling(ScalingStrategy):
    def build(self):
        return StandardScaler()


class MinMaxScaling(ScalingStrategy):
    def build(self):
        return MinMaxScaler()


class NoScaling(ScalingStrategy):
    def build(self):
        return "passthrough"
