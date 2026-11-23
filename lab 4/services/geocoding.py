import requests

url = "https://geocoding-api.open-meteo.com/v1/search"

def get_coordinates(city_name):

    params = {
        "name": city_name,
        "count": 5,
        "language": "uk",
        "format": "json"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        print(response.status_code)
        response.raise_for_status()

        data = response.json()

        results = data.get("results")

        if not results:
            raise ValueError("Місто не знайдено")

        city = results[0]

        latitude = city["latitude"]
        longitude = city["longitude"]

        return latitude, longitude

    except requests.exceptions.Timeout:
        raise TimeoutError("Час очікування відповіді вичерпано")

    except requests.exceptions.ConnectionError:
        raise ConnectionError("Не вдалося підключитися до сервера")

    except requests.exceptions.HTTPError as error:
        raise RuntimeError(f"Помилка HTTP-запиту: {error}")

    except requests.exceptions.JSONDecodeError:
        raise ValueError("Сервер повернув некоректний JSON")

    except (KeyError, TypeError, IndexError):
        raise ValueError("Отримано некоректні дані про місто")