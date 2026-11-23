from Customer import Customer
from Operator import Operator
from Bill import Bill


def main():
    customers = []
    operators = []
    bills = []

    operator1 = Operator(0, 2.0, 1.0, 0.5, 10)
    operator2 = Operator(1, 3.0, 1.5, 0.7, 15)

    operators.append(operator1)
    operators.append(operator2)

    bill1 = operator1.createBill(100)
    bill2 = operator1.createBill(200)

    bills.append(bill1)
    bills.append(bill2)

    customer1 = Customer(0,"Diana", 20,[operator1,operator2],[bill1],100)
    customer1.set_default_operator()
    customer2 = Customer(1,"Andrii",17,[operator1],[bill2],200)
    customer2.set_default_operator()
    customers.append(customer1)
    customers.append(customer2)

    customer1.talk(10, customer2)
    customer1.message(3,customer2) 
    customer1.connection( 50)
    customer1.bill.pay( 10)
    
    customer1.talk(10, customer2)
    customer1.message(3,customer2) 
    customer1.connection(50)
    customer1.bill.pay( 10)
    customer1.bill.changeTheLimit(200)
    customer1.connection(50)
   


if __name__ == "__main__":
    main()