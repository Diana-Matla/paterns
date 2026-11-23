from services.weather_facade import WeatherFacade
from recommendation_context import RecommendationContext
from strategies.clothing_strategy import ClothingStrategy
from strategies.rain_strategy import RainStrategy
from strategies.walk_strategy import WalkStrategy
from database.weather_history import WeatherHistory

facade = WeatherFacade()

history = None

try:
    history = WeatherHistory("weather_history.db")
    history.create_table()

    cities = ["Львів", "Київ", "Одеса"]

    for city in cities:
        print(f"ПРОГНОЗ ДЛЯ МІСТА: {city}")

        try:
            weather_list = facade.get_weather(city)

            print("\nПогодинний прогноз:")

            for weather in weather_list:
                print(f"Час: {weather.forecast_time}")
                print(f"Температура: {weather.temperature} °C")
                print(f"Ймовірність опадів: {weather.precipitation} %")
                print("-" * 45)

        except (ValueError, TimeoutError, ConnectionError, RuntimeError) as error:
            print(f"Помилка: {error}")
            continue

        print(f"Отримано записів прогнозу: {len(weather_list)}")

        # Збереження прогнозу
        history.save(weather_list)

        # Перевірка стратегій на однакових погодних даних
        context = RecommendationContext(WalkStrategy())

        print("\nРекомендація для прогулянки:")
        print(context.recommend(weather_list))

        context.set_strategy(ClothingStrategy())
        print("\nРекомендація щодо одягу:")
        print(context.recommend(weather_list))

        context.set_strategy(RainStrategy())
        print("\nРекомендація щодо опадів:")
        print(context.recommend(weather_list))


    print("ПЕРЕВІРКА ІСТОРІЇ")


    recent_history = history.get_recent(5)

    print("\nОстанні 5 записів:")
    for record in recent_history:
        print(record)

    city_history = history.get_city_history("Львів")

    print(f"\nКількість записів: {len(city_history)}")


finally:
    if history is not None:
        history.close()
        print("\nЗ'єднання з базою даних закрито.")
