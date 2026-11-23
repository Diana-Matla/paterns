from Bill import Bill


class Operator:
    def __init__(self, id, talkingCharge, messageCost, netWorkCharge, discountRate):
        self.id = id
        self.talkingCharge = talkingCharge
        self.messageCost = messageCost
        self.netWorkCharge = netWorkCharge
        self.discountRate = discountRate

    # TODO:
    def discount(self, *args) -> float:
        # TODO: move discount logic here
        ...

    def calculate_talking_cost(self, minute,customer1):
        sum = self.talkingCharge * minute
        if customer1.age < 18 or customer1.age > 65:
            return sum - (sum * self.discountRate/100)
        else: 
            return sum  
        
    def calculate_message_cost(self, quantity, customer1, customer2):
        sum = self.messageCost * quantity 
        if customer1.default_operator == customer2.default_operator:
            return sum - (sum * self.discountRate/100)
        else: return sum

    def calculateNetworkCost(self, amount):
        return self.netWorkCharge * amount 

    def createBill(self, limitingAmount, customer_name="John Doe"):
        return Bill(limitingAmount, customer_name=customer_name)


        


