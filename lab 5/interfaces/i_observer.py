from abc import ABC, abstractmethod
from .i_acct import IAcct

class IObserver(ABC):
    @abstractmethod
    def update(self, account: IAcct, amount: int) -> None:
        pass

    