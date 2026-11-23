import math 
from abc import ABC, abstractmethod

class IPort(ABC):

    @abstractmethod
    def incomingShip(self, s):
        pass

    @abstractmethod
    def outgoingShip(self, s):
        pass

class Port(IPort):
    def __init__(self, id, latitude, longitude):
        self.id = id 
        self.ids = [] 
        self.latitude = latitude
        self.longitude = longitude 
        self.containers = []  
        self.history = [] 
        self.current = []  

    def get_distance(self, other: Port):
        R = 6371  # радіус Землі в км
        lat1, lon1 = math.radians(self.latitude), math.radians(self.longitude)
        lat2, lon2 = math.radians(other.latitude), math.radians(other.longitude)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
        return 2 * R * math.asin(math.sqrt(a))

    def incomingShip(self, s):
        if s not in self.current:
            self.current.append(s)


    def outgoingShip(self, s):
        if s in self.current:
            self.current.remove(s)

