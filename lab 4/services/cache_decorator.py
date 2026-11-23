
import time

cache = {}

def cache_decorator(func):
    def wrapper(*args, **kwargs):
        key = (args[0], args[1])

        if key in cache:
            print("Дані знайдено в кеші")
            current_time = time.time()
            saved_at = cache[key]["time"]

            if current_time - saved_at < 600:
                return cache[key]["data"]
            else:
                print("Час зберігання кешу закінчився")

        else:
            print("Даних у кеші немає")

        result = func(*args, **kwargs)

        cache[key] = {
            "data": result,
            "time": time.time()
        }

        return cache[key]["data"]

    return wrapper
