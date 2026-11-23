from strategies.base_strategy import RecommendationStrategy


class ClothingStrategy(RecommendationStrategy):

    def recommend(self, weather_list):

        min_temperature = weather_list[0].temperature

        for weather in weather_list[:3]:

            if weather.temperature < min_temperature:
                min_temperature = weather.temperature

        if min_temperature >= 25:
            return "Рекомендується легкий одяг"

        elif min_temperature >= 15:
            return "Рекомендується легкий одяг та кофта"

        elif min_temperature >= 5:
            return "Рекомендується куртка"

        else:
            return "Рекомендується теплий одяг та зимова куртка"