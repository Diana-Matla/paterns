from interfaces.i_observer import IObserver
from interfaces.i_acct import IAcct
from controllers.atm_controller import ATMController

from abc import ABC, abstractmethod
from typing import final

class Customer(IObserver):
    def __init__(self, name:str, atm: ATMController):
        self.name = name
        self.atm = atm

    def _should_withdraw(self, amount: int) -> bool:
        return True
    
    @abstractmethod
    def _calc_withdraw_amount(self, amount: int) -> int:
        pass

    def withdraw(self, amount: int) -> bool:
        return self.atm.handleWithdrawal(amount)

    def _after_withdraw(self, withdrawn) -> None:
        pass

    @final
    def update(self, account: IAcct, amount: int) -> None:
        if self._should_withdraw(amount):
            withdrawn = self._calc_withdraw_amount(amount)

            if withdrawn > 0:
                if self.withdraw(withdrawn):
                    self._after_withdraw(withdrawn)


    