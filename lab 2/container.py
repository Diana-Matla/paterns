from abc import ABC, abstractmethod

class Container(ABC):
    def __init__(self, id, weight):
        self.id = id 
        self.weight = weight 

    @abstractmethod
    def consumption(self):
        pass
    
    def equals(self, other):
        return (type(self) is type(other)
                and self.id == other.id
                and self.weight == other.weight)


class BasicContainer(Container):
    def consumption(self):
        return 2.50 * self.weight


class HeavyContainer(Container):
    def consumption(self):
        return 3.00 * self.weight


class RefrigeratedContainer(HeavyContainer):
    def consumption(self):
        return 5.00 * self.weight


class LiquidContainer(HeavyContainer):
    def consumption(self):
        return 4.00 * self.weight