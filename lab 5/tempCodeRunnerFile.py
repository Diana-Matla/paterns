from models.account import Account
from controllers.atm_controller import ATMController
from models.regular_customer import RegularCustomer
from models.premium_customer import PremiumCustomer


def main():
    # Створюємо рахунок
    account = Account(1000)

    # Створюємо банкомат
    atm = ATMController(account)

    # Створюємо клієнтів
    regular = RegularCustomer("Anna", atm)
    premium = PremiumCustomer("Oleh", atm)

    # Клієнти авторизуються — підписуємо їх на сповіщення
    account.attach(regular)
    account.attach(premium)

    print("Initial balance:", account.getBalance())

    # Перше поповнення
    print("\n--- Deposit 200 UAH ---")
    account.deposit(200)
    print("Balance:", account.getBalance())

    # Друге поповнення
    print("\n--- Deposit 600 UAH ---")
    account.deposit(600)
    print("Balance:", account.getBalance())

    # Premium-клієнт виходить із системи
    account.detach(premium)

    # Третє поповнення — premium вже не отримує сповіщення
    print("\n--- Deposit 1000 UAH ---")
    account.deposit(1000)
    print("Balance:", account.getBalance())

    # Regular-клієнт виходить із системи
    account.detach(regular)


if __name__ == "__main__":
    main()