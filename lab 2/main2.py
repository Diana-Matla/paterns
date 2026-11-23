import json
from Port import Port
from Ship import Ship
from container import (BasicContainer,HeavyContainer,RefrigeratedContainer,LiquidContainer)
from idGenerator import IdGenerator


input_file = "input.json"
output_file = "output.json"


def main():
    try:
        with open(input_file, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (KeyError, TypeError, ValueError) as error:
        print(f"Помилка читання файлу {input_file}: {error}")
        return

    process_data(data)

    output = get_output()

    try:
        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(
                output,
                file,
                indent=4,
                ensure_ascii=False
            )
    except (KeyError, TypeError, ValueError) as error:
        print(f"Помилка запису в файл {output_file}")

    print(f"Результат записано у файл {output_file}")


def process_data(data):
    try:
        for operation in data["operations"]:
            process_action(operation)
    except (KeyError, TypeError, ValueError) as error:
        print(f"Помилка обробки файлу: {error}")


def process_action(operation):
    action = operation["action"]
    match action:
        case "create_port":
            do_create_port(operation)
        case "create_container":
            do_create_container(operation)
        case "create_ship":
            do_create_ship(operation)
        case "load":
            do_load(operation)
        case "unload":
            do_unload(operation)
        case "sail_to":
            do_sail_to(operation)
        case "refuel":
            do_refuel(operation)
        case _:
            raise ValueError(f"Невідома операція: {action}")

    print(f"{action}: виконано")


ports = {}
port_ids = IdGenerator()

containers = {}
container_ids = IdGenerator()

ships = {}
ship_ids = IdGenerator()


def do_create_port(operation):
    port_id = port_ids.next_id()
    
    try:
        port = Port(
            port_id,
            operation["latitude"],
            operation["longitude"]
        )
        ports[port_id] = port
    except (KeyError, TypeError, ValueError) as error:
        print(f"Помилка при роботі з портом ""{port_id}""")
        

def do_create_container(operation):
    container_id = container_ids.next_id()

    try:
        weight = operation["weight"]
        container_type = operation.get("type")
        port_id = operation.get("portId")
    except (KeyError, TypeError, ValueError) as error:
        print(f"Помилка при роботі з контейнером ""{container_id}""")

    if port_id is None or port_id not in ports:
        raise ValueError("Не знайдено порт для контейнера")

    match container_type:
        case "R":
            container = RefrigeratedContainer(container_id, weight)
        case "L":
            container = LiquidContainer(container_id, weight)
        case _:
            if weight <= 3000:
                container = BasicContainer(container_id, weight)
            else:
                container = HeavyContainer(container_id, weight)

    containers[container_id] = container
    ports[port_id].containers.append(container)


def do_create_ship(operation):
    ship_id = ship_ids.next_id()
    print(f"create ship {ship_id}")

    port_id = operation["portId"]

    if port_id not in ports:
        raise ValueError("Порт не знайдено")

    ship = Ship(
        id = ship_id,
        currentPort = ports[port_id],
        fuel = operation["fuel"],
        fuelConsumptionPerKM = operation["fuelConsumptionPerKM"],
        totalWeightCapacity = operation["totalWeightCapacity"],
        maxNumberOfContainers = operation["maxNumberOfAllContainers"],
        maxNumberOfHeavyContainers = operation["maxNumberOfHeavyContainers"],
        maxNumberOfLContainers = operation["maxNumberOfLiquidContainers"],
        maxNumberOfRContainers = operation["maxNumberOfRefrigeratedContainers"]
    )

    ships[ship_id] = ship
    ship.currentPort.incomingShip(ship)


def do_load(operation):
    print("load ship")

    ship = ships.get(operation["shipId"])
    container = containers.get(operation["containerId"])


    if ship is None or container is None:
        raise ValueError("Корабель або контейнер не знайдено")

    if not ship.load(container):
        raise ValueError("Не вдалося завантажити контейнер")


def do_unload(operation):
    print("unload ship")

    ship = ships.get(operation["shipId"])
    container = containers.get(operation["containerId"])

    if ship is None or container is None:
        raise ValueError("Корабель або контейнер не знайдено")

    if not ship.unload(container):
        raise ValueError("Не вдалося вивантажити контейнер")


def do_sail_to(operation):
    print("sail to")

    ship = ships.get(operation["shipId"])
    port = ports.get(operation["portId"])

    if ship is None or port is None:
        raise ValueError("Корабель або порт не знайдено")

    if not ship.sail_to(port):
        raise ValueError("Недостатньо пального для переходу")


def do_refuel(operation):
    print("refuel")

    ship = ships.get(operation["shipId"])
    amount = operation["amount"]

    if ship is None:
        raise ValueError("Корабель не знайдено")

    if amount <= 0:
        raise ValueError("Кількість пального має бути додатною")

    ship.refuel(amount)


def get_output():
    output = {}

    for port_id in sorted(ports):
        port = ports[port_id]

        port_data = {
            "lat": port.latitude,
            "lon": port.longitude
        }

        port_data.update(get_container_ids(port.containers))

        current_ships = sorted(
            port.current,
            key=lambda ship: ship.id
        )

        for ship in current_ships:
            ship_data = {
                "fuel_left": ship.fuel
            }
            ship_data.update(get_container_ids(ship.get_containers()))
            port_data[f"ship_{ship.id}"] = ship_data

        output[f"Port {port_id}"] = port_data

    return output



def get_container_type(container):
    if isinstance(container, RefrigeratedContainer):
        return "refrigerated_container"
    elif isinstance(container, LiquidContainer):
        return "liquid_container"
    elif isinstance(container, HeavyContainer):
        return "heavy_container"
    else:
        return "basic_container"

def get_container_ids(containers):
    result = {
        "basic_container": [],
        "heavy_container": [],
        "refrigerated_container": [],
        "liquid_container": []
    }

    for container in containers:
        container_type = get_container_type(container)
        result[container_type].append(container.id)

    for ids in result.values():
        ids.sort()

    return result



if __name__ == "__main__":
    main()
