import json
from Port import Port
from Ship import Ship
from container import (BasicContainer,HeavyContainer,RefrigeratedContainer,LiquidContainer)
from idGenerator import IdGenerator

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

def main():
    with open("input.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    ports = {}
    ships = {}
    containers = {}

    port_ids = IdGenerator()
    ship_ids = IdGenerator()
    container_ids = IdGenerator()

    for operation in data["operations"]:
        action = operation["action"]

        try:
            if action == "create_port":
                port_id = port_ids.next_id()

                port = Port(
                    port_id,
                    operation["latitude"],
                    operation["longitude"]
                )

                ports[port_id] = port

            elif action == "create_container":
                container_id = container_ids.next_id()
                weight = operation["weight"]
                container_type = operation.get("type")

                if container_type == "R":
                    container = RefrigeratedContainer(
                        container_id, weight
                    )
                elif container_type == "L":
                    container = LiquidContainer(
                        container_id, weight
                    )
                elif weight <= 3000:
                    container = BasicContainer(
                        container_id, weight
                    )
                else:
                    container = HeavyContainer(
                        container_id, weight
                    )

                containers[container_id] = container

                port_id = operation.get("portId")

                if port_id is None and ports:
                    port_id = min(ports)

                if port_id is None or port_id not in ports:
                    raise ValueError(
                        "Не знайдено порт для контейнера"
                    )

                ports[port_id].containers.append(container)

            elif action == "create_ship":
                ship_id = ship_ids.next_id()
                port_id = operation["portId"]

                if port_id not in ports:
                    raise ValueError("Порт не знайдено")

                ship = Ship(
                    id=ship_id,
                    currentPort=ports[port_id],
                    fuel=operation["fuel"],
                    fuelConsumptionPerKM=operation[
                        "fuelConsumptionPerKM"
                    ],
                    totalWeightCapacity=operation[
                        "totalWeightCapacity"
                    ],
                    maxNumberOfContainers=operation[
                        "maxNumberOfAllContainers"
                    ],
                    maxNumberOfHeavyContainers=operation[
                        "maxNumberOfHeavyContainers"
                    ],
                    maxNumberOfLContainers=operation[
                        "maxNumberOfLiquidContainers"
                    ],
                    maxNumberOfRContainers=operation[
                        "maxNumberOfRefrigeratedContainers"
                    ]
                )

                ships[ship_id] = ship
                ship.currentPort.incomingShip(ship)

            elif action == "load":
                ship = ships.get(operation["shipId"])
                container = containers.get(operation["containerId"])

                if ship is None or container is None:
                    raise ValueError(
                        "Корабель або контейнер не знайдено"
                    )

                if not ship.load(container):
                    raise ValueError(
                        "Не вдалося завантажити контейнер"
                    )

            elif action == "unload":
                ship = ships.get(operation["shipId"])
                container = containers.get(operation["containerId"])

                if ship is None or container is None:
                    raise ValueError(
                        "Корабель або контейнер не знайдено"
                    )

                if not ship.unload(container):
                    raise ValueError(
                        "Не вдалося вивантажити контейнер"
                    )

            elif action == "sail_to":
                ship = ships.get(operation["shipId"])
                port = ports.get(operation["portId"])

                if ship is None or port is None:
                    raise ValueError(
                        "Корабель або порт не знайдено"
                    )

                if not ship.sail_to(port):
                    raise ValueError(
                        "Недостатньо пального для переходу"
                    )

            elif action == "refuel":
                ship = ships.get(operation["shipId"])
                amount = operation["amount"]

                if ship is None:
                    raise ValueError("Корабель не знайдено")

                if amount <= 0:
                    raise ValueError(
                        "Кількість пального має бути додатною"
                    )

                ship.refuel(amount)

            else:
                raise ValueError(
                    f"Невідома операція: {action}"
                )

            print(f"{action}: виконано")

        except (KeyError, TypeError, ValueError) as error:
            print(f"{action}: помилка — {error}")

    output = {}

    for port_id in sorted(ports):
        port = ports[port_id]

        port_data = {
            "lat": round(port.latitude, 2),
            "lon": round(port.longitude, 2)
        }

        port_data.update(get_container_ids(port.containers))

        current_ships = sorted(
            port.current,
            key=lambda ship: ship.id
        )

        for ship in current_ships:
            ship_data = {
                "fuel_left": round(ship.fuel, 2)
            }

            ship_data.update(
                get_container_ids(ship.get_containers())
            )

            port_data[f"ship_{ship.id}"] = ship_data

        output[f"Port {port_id}"] = port_data

    with open("output.json", "w", encoding="utf-8") as file:
        json.dump(
            output,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Результат записано у файл output.json")


if __name__ == "__main__":
    main()
