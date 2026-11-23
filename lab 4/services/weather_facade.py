from services.geocoding import get_coordinates
from services.forecast_provider import get_forecast
from services.weather_adapter import WeatherAdapter

class WeatherFacade():

    def get_weather(self, city_name):

        latitude, longitude  = get_coordinates(city_name)

        data = get_forecast(latitude,longitude)

        weather = WeatherAdapter()

        weather_list = weather.adapt(data, city_name, latitude, longitude)

        return weather_list
        