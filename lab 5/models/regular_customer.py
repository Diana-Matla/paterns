from .customer import Customer

class RegularCustomer(Customer):
    def _calc_withdraw_amount(self, amount: int) -> int:
        return int(amount * 0.1)