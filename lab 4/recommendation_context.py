class RecommendationContext():
    def __init__(self, strategy):
        self.strategy = strategy

    def recommend(self, weather_list):
        return self.strategy.recommend(weather_list)

    def set_strategy(self, strategy):
        self.strategy = strategy
        

