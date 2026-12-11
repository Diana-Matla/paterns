from abc import ABC, abstractmethod

class IAcct(ABC):
    @abstractmethod
    def getBalance(self) -> int:
        pass

    @abstractmethod
    def withdraw(self, amount:int) -> None:
        pass

    @abstractmethod
    def deposit(self, amount:int) -> None:
        pass
