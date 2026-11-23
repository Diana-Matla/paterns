class WeatherData():
    def __init__(self, city_name, time,temperature, precipitation, latitude, longitude):
        self.city_name = city_name
        self.forecast_time = time
        self.temperature = temperature
        self.precipitation = precipitation
        self.latitude = latitude
        self.longitude = longitude
