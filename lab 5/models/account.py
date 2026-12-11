from interfaces.i_acct import IAcct
from interfaces.i_subject import ISubject
from interfaces.i_observer import IObserver

class Account(IAcct, ISubject):
    def __init__(self, balance):
        self.balance = balance
        self.observers = []

    def attach(self, observer: IObserver) -> None:
        if observer not in self.observers:
            self.observers.append(observer)

    def detach(self, observer: IObserver) -> None:
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, amount:int) -> None:
        for observer in self.observers.copy():
            observer.update(self, amount)

    def getBalance(self) -> int:
        return self.balance

    def withdraw(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient funds")

        self.balance -= amount

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount
        self.notify(amount)