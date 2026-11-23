from services.weather_data import WeatherData

class WeatherAdapter():
    def adapt(self, data, city_name, latitude, longitude):
        try:
            hourly = data["hourly"]

            times = hourly["time"]
            temperatures = hourly["temperature_2m"]
            precipitation = hourly["precipitation_probability"]

            if not (len(times) == len(temperatures) == len(precipitation)):
                raise ValueError("Кількість погодних даних не збігається")

        except (KeyError, TypeError):
            raise ValueError("Отримано некоректну структуру прогнозу")

        weather_list = []

        for i in range(len(times)):
            weather = WeatherData(city_name, times[i], temperatures[i], precipitation[i], latitude, longitude )
            weather_list.append(weather)

        return weather_list