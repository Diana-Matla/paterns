
import unittest
import requests

from unittest.mock import Mock, patch

from services.geocoding import get_coordinates
from services.forecast_provider import get_forecast
from services.cache_decorator import cache, cache_decorator
from database.weather_history import WeatherHistory


class TestWeatherErrors(unittest.TestCase):

    def test_cache(self):
        from unittest.mock import Mock

        api_function = Mock(side_effect=["Прогноз 1", "Прогноз 2"])

        @cache_decorator
        def get_forecast(latitude, longitude):
            return api_function(latitude, longitude)

        with patch("services.cache_decorator.time.time", side_effect=[100, 101, 701, 702]):

            # Перший запит
            first_result = get_forecast(49.8397, 24.0297)

            # Повторний запит до завершення TTL
            second_result = get_forecast(49.8397, 24.0297)

            # Запит після завершення TTL
            third_result = get_forecast(49.8397, 24.0297)

        self.assertEqual(first_result, second_result)
        self.assertNotEqual(second_result, third_result)
        self.assertEqual(api_function.call_count, 2)

    def test_database_error(self):
        history = WeatherHistory(":memory:")
        history.create_table()
        history.close()

        result = history.get_recent()

        self.assertEqual(result, [])

    def setUp(self):
        cache.clear()

    def create_response(self, error_type):
        response = Mock()
        response.status_code = 200

        if error_type == "http":
            response.raise_for_status.side_effect = requests.exceptions.HTTPError("HTTP error")

        elif error_type == "json":
            response.raise_for_status.return_value = None
            response.json.side_effect = requests.exceptions.JSONDecodeError(
                "Invalid JSON", "", 0
            )

        return response

    def test_geocoding_timeout(self):
        with patch(
            "services.geocoding.requests.get",
            side_effect=requests.exceptions.Timeout
        ):
            with self.assertRaises(TimeoutError):
                get_coordinates("Львів")

    def test_geocoding_connection_error(self):
        with patch(
            "services.geocoding.requests.get",
            side_effect=requests.exceptions.ConnectionError
        ):
            with self.assertRaises(ConnectionError):
                get_coordinates("Львів")

    def test_geocoding_http_error(self):
        response = self.create_response("http")

        with patch("services.geocoding.requests.get", return_value=response):
            with self.assertRaises(RuntimeError):
                get_coordinates("Львів")

    def test_geocoding_json_error(self):
        response = self.create_response("json")

        with patch("services.geocoding.requests.get", return_value=response):
            with self.assertRaises(ValueError):
                get_coordinates("Львів")

    def test_forecast_timeout(self):
        with patch(
            "services.forecast_provider.requests.get",
            side_effect=requests.exceptions.Timeout
        ):
            with self.assertRaises(TimeoutError):
                get_forecast(49.8397, 24.0297)

    def test_forecast_connection_error(self):
        with patch(
            "services.forecast_provider.requests.get",
            side_effect=requests.exceptions.ConnectionError
        ):
            with self.assertRaises(ConnectionError):
                get_forecast(49.8397, 24.0297)

    def test_forecast_http_error(self):
        response = self.create_response("http")

        with patch("services.forecast_provider.requests.get", return_value=response):
            with self.assertRaises(RuntimeError):
                get_forecast(49.8397, 24.0297)

    def test_forecast_json_error(self):
        response = self.create_response("json")

        with patch("services.forecast_provider.requests.get", return_value=response):
            with self.assertRaises(ValueError):
                get_forecast(49.8397, 24.0297)


if __name__ == "__main__":
    unittest.main()
