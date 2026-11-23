class Customer:
    def __init__(self, id, name, age, operators, bills, limitingAmount):
        self.id = id 
        self.name = name 
        self.age = age
        self.operators = operators
        self.default_operator = None
        self.bills = bills
        self.bill = bills[0]

    def set_default_operator(self) -> None:
        if self.operators:
            self.default_operator = self.operators[0]

    def talk(self, minute, other: "Customer"):
        price = self.default_operator.calculate_talking_cost(minute, self)

        if self.bill.check(price):
            self.bill.add(price)
            print(f"{self.name} talks for {minute} minutes")
            print(f"Price: {price}")

        else: print(self.name, "can not talk for", minute, "minutes, not enough money")
        

    def message (self, quantity, customer2):
        price = self.default_operator.calculate_message_cost( quantity, self,  customer2)

        if self.bill.check(price) == True:
            self.bill.add(price)
            print(self.name, "sends", quantity, "messages")
            print("Price:", price)

        else: print(self.name, "can not send", quantity, "messages, not enough money")

    def connection(self, amount):
        price = self.default_operator.calculateNetworkCost(amount)

        if self.bill.check(price) == True:
            self.bill.add(price)
            print(self.name, "connects to Internet", amount, "Mb")
            print("Price:", price)

        else: print({self.name}, "can not connect to Internet, not enough money")   

    def set_operator(self, number):
        # TODO: check operator index
        self.default_operator = self.operators[number]
        print(self.name, "changes operator ")

    def set_bill (self, number):
        self.bill = self.bills[number]
        print(self.name, "changes bill ")
    
    #age getter
    @property
    def age(self):
        return self._age
    
    # age setter
    @age.setter
    def age(self, value):
        if value >= 0:
            self._age = value
