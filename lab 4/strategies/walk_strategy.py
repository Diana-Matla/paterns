from strategies.base_strategy import RecommendationStrategy


class WalkStrategy(RecommendationStrategy):

    def recommend(self, weather_list):

        for weather in weather_list[:3]:

            temperature = weather.temperature
            precipitation = weather.precipitation

            if temperature < 5 or precipitation > 50:
                return "Погода несприятлива для прогулянки"

            elif temperature < 15 or precipitation > 30:
                return "Для прогулянки потрібен відповідний одяг"

        return "Погода сприятлива для прогулянки"