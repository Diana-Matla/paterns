import requests
from services.cache_decorator import cache_decorator


@cache_decorator
def get_forecast(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,precipitation_probability",
        "forecast_days": 1,
        "timezone": "auto"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        print(response.status_code)

        response.raise_for_status()

        data = response.json()

        return data

    except requests.exceptions.Timeout:
        raise TimeoutError("Час очікування відповіді від сервера вичерпано")

    except requests.exceptions.ConnectionError:
        raise ConnectionError("Не вдалося підключитися до сервера")

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(f"Помилка HTTP-запиту: {error}")
    except requests.exceptions.JSONDecodeError:
        raise ValueError("Сервер повернув некоректний JSON")