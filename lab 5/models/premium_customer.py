from .customer import Customer

class PremiumCustomer(Customer):
    def _should_withdraw(self, amount: int) -> bool:
        return amount >= 500

    def _calc_withdraw_amount(self, amount: int) -> int:
        return int(amount * 0.5)

    def _after_withdraw(self, withdrawn) -> None:
        print(f"Premium customer withdrew {withdrawn} UAH")