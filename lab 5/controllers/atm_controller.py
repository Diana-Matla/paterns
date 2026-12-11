from interfaces.i_acct import IAcct

class ATMController():
    def __init__(self, account: IAcct):
        self.account = account

    def handleWithdrawal(self, amount: int) -> bool:
        if self.account.getBalance() >= amount:
            self.account.withdraw(amount)
            return True
        else:
            print("Недостатньо коштів на рахунку")
            return False
