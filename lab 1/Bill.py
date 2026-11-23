class Bill:
    '''docstrings'''

    def __init__(self, limitingAmount: float, customer_name: str="") -> None:
        self.limitingAmount: float = limitingAmount
        self.customer_name: str = customer_name
        self.currentDebt = 0

    def check(self, amount) -> bool:
        if self.currentDebt + amount <= self.limitingAmount: return True
        else: return False 

    def add(self, amount):
        # TODO: we may check() here
        self.currentDebt +=  amount 

    def pay(self, amount):
        if self.currentDebt >= amount:   
            self.currentDebt -= amount
            print("Paid:", amount, "Current debt: ",  self.currentDebt)
        else: print("Too much")

    def changeTheLimit(self, amount):
        self.limitingAmount = amount
        print("The limit was changed to", amount)
