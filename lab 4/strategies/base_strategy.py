from abc import ABC, abstractmethod

class RecommendationStrategy(ABC):

    @abstractmethod
    def recommend(self, weather_list):
        pass