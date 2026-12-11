from abc import ABC, abstractmethod


class ModelStrategy(ABC):
    def __init__(self, **params):
        self.params = params

    @abstractmethod
    def build(self):
        ...
