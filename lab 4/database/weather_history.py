import sqlite3
from datetime import datetime


class WeatherHistory():
    def __init__(self, database):
        self.database = database
        try:
            self.connection = sqlite3.connect(database)
            self.cursor = self.connection.cursor()
        except sqlite3.Error as error:
            print(f"Помилка з'єднання: {error}")
            raise

    def create_table(self):
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS forecast_history(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                retrieved_at TEXT NOT NULL,
                forecast_time TEXT NOT NULL, 
                temperature_c REAL NOT NULL,
                precipitation_probability INTEGER NOT NULL,
                source TEXT NOT NULL)
            """)
            self.connection.commit()
        except sqlite3.Error as error:
            print(f"Помилка створення таблиці: {error}")




    def save(self, weather_list ):
        try:
            retrieved_at = datetime.now().isoformat(timespec="seconds")
            for weather in weather_list:
                self.cursor.execute("""
                    INSERT INTO forecast_history(city, latitude, longitude,retrieved_at,forecast_time, temperature_c,precipitation_probability,source)
                    VALUES(?,?,?,?,?,?,?,?)
                    """,(weather.city_name, weather.latitude, weather.longitude, retrieved_at, weather.forecast_time,weather.temperature, weather.precipitation, "Open-Meteo"))
            self.connection.commit()
        except sqlite3.Error as error:
            print(f"Помилка в збереженні історії: {error}")
            self.connection.rollback()

    def get_recent(self, limit = 10):
        try:
            self.cursor.execute("""
                SELECT * FROM forecast_history
                ORDER BY retrieved_at DESC
                LIMIT ?
                """,(limit,))
            history = self.cursor.fetchall()
            return history
        except sqlite3.Error as error:
            print(f"Помилка запиту: {error}")
            return []

    def get_city_history(self, city_name):
        try:
            self.cursor.execute("""
                SELECT * FROM forecast_history
                WHERE city = ?
                ORDER BY retrieved_at DESC
                """,(city_name,))
            history = self.cursor.fetchall()
            return history
        except sqlite3.Error as error:
            print(f"Помилка запиту: {error}")
            return []

    def close(self):
        self.connection.close()


