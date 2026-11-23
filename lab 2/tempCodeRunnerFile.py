def do_load(operation):
    print("load ship")

    ship = ships.get(operation["shipId"])
    container = containers.get(operation["containerId"])
    

    if ship is None or container is None:
        raise ValueError("Корабель або контейнер не знайдено")

    if not ship.load(container):
        raise ValueError("Не вдалося завантажити контейнер")