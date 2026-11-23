from strategies.base_strategy import RecommendationStrategy


class RainStrategy(RecommendationStrategy):

    def recommend(self, weather_list):

        max_precipitation = weather_list[0].precipitation

        for weather in weather_list[:3]:

            if weather.precipitation > max_precipitation:
                max_precipitation = weather.precipitation

        if max_precipitation >= 70:
            return "Висока ймовірність опадів. Візьміть парасольку"

        elif max_precipitation >= 30:
            return "Можливі опади. Бажано взяти парасольку"

        else:
            return "Ймовірність опадів низька. Парасолька не потрібна"