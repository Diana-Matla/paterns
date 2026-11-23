from abc import ABC, abstractmethod
from Port import Port
from container import Container, HeavyContainer, RefrigeratedContainer, LiquidContainer

class IShip(ABC):

    @abstractmethod
    def sail_to(self, p):
        pass

    @abstractmethod
    def refuel(self, newFuel):
        pass

    @abstractmethod
    def load(self, cont):
        pass

    @abstractmethod
    def unload(self, cont):
        pass

      
class Ship(IShip):
    def __init__(self, id, currentPort, fuel,fuelConsumptionPerKM,totalWeightCapacity, maxNumberOfContainers, maxNumberOfHeavyContainers, maxNumberOfLContainers, maxNumberOfRContainers):
        self.id = id 
        self.currentPort = currentPort
        self.fuel = fuel
        self.fuelConsumptionPerKM = fuelConsumptionPerKM
        self.totalWeightCapacity = totalWeightCapacity
        self.containers = []
        self.maxNumberOfContainers = maxNumberOfContainers
        self.maxNumberOfHeavyContainers = maxNumberOfHeavyContainers
        self.maxNumberOfLContainers = maxNumberOfLContainers
        self.maxNumberOfRContainers = maxNumberOfRContainers


    def get_containers(self):
        return sorted(self.containers, key=lambda c: c.id)

    def sail_to(self, p: Port) -> bool:
        distance = self.currentPort.get_distance(p)

        consumption_per_km = self.fuelConsumptionPerKM

        for container in self.containers:
            consumption_per_km += container.consumption()

        fuel_needed = consumption_per_km * distance
        
        if fuel_needed <= self.fuel:
            self.fuel -= fuel_needed
            self.currentPort.outgoingShip(self)
            p.incomingShip(self)
            self.currentPort = p
            return True
        return False
    
    def refuel(self, newFuel):
        if newFuel > 0:
            self.fuel += newFuel

    def load(self, c: Container ) -> bool:
        if c not in self.currentPort.containers:
            return False

        if len(self.containers) + 1 > self.maxNumberOfContainers:
            return False

        total_weight = sum(x.weight for x in self.containers)
        if total_weight + c.weight > self.totalWeightCapacity:
            return False

        if isinstance(c, HeavyContainer):
            heavy_count = sum(1 for x in self.containers if isinstance(x, HeavyContainer))
            if heavy_count + 1 > self.maxNumberOfHeavyContainers:
                return False

        if isinstance(c, RefrigeratedContainer):
            r_count = sum(1 for x in self.containers if isinstance(x, RefrigeratedContainer))
            if r_count + 1 > self.maxNumberOfRContainers:
                return False

        if isinstance(c, LiquidContainer):
            l_count = sum(1 for x in self.containers if isinstance(x, LiquidContainer))
            if l_count + 1 > self.maxNumberOfLContainers:
                return False

        self.currentPort.containers.remove(c)
        self.containers.append(c)
        return True
    
    def unload(self, c: Container ) -> bool:
        if c not in self.containers:
            return False
        self.containers.remove(c)
        self.currentPort.containers.append(c)
        return True

    
    