"""Задача 5.5: банківські рахунки."""
from validators import (
    require_in_range, require_non_negative, require_number, require_positive,
)

PERCENT = 100
INSUFFICIENT_FUNDS = "недостатньо коштів на рахунку"


class Account:
    """Рахунок із балансом; зняти більше за баланс не можна."""

    def __init__(self, balance=0):
        """Створити рахунок із початковим балансом (>= 0)."""
        self._balance = require_non_negative(balance, "balance")

    @property
    def balance(self):
        """Поточний баланс."""
        return self._balance

    def deposit(self, amount):
        """Покласти додатну суму."""
        self._balance += require_positive(amount, "amount")

    def withdraw(self, amount):
        """Зняти суму, не більшу за баланс (інакше ValueError)."""
        if require_positive(amount, "amount") > self._balance:
            raise ValueError(INSUFFICIENT_FUNDS)
        self._balance -= amount


class SavingsAccount(Account):
    """Накопичувальний рахунок із річним відсотком."""

    def __init__(self, balance=0, rate=0):
        """Створити рахунок; rate — відсоток 0..100."""
        super().__init__(balance)
        bounds = (0, PERCENT)
        self._rate = require_in_range(require_number(rate, "rate"),
                                      bounds, "rate")

    @property
    def rate(self):
        """Відсоток нарахування."""
        return self._rate

    def add_interest(self):
        """Нарахувати відсоток на поточний баланс."""
        self._balance += self._balance * self._rate / PERCENT


class CheckingAccount(Account):
    """Поточний рахунок, що дозволяє йти в мінус до ліміту овердрафту."""

    def __init__(self, balance=0, overdraft_limit=0):
        """Створити рахунок; ліміт овердрафту не від'ємний."""
        super().__init__(balance)
        self._limit = require_non_negative(overdraft_limit, "overdraft_limit")

    @property
    def overdraft_limit(self):
        """Ліміт овердрафту."""
        return self._limit

    def withdraw(self, amount):
        """Зняти суму з урахуванням овердрафту (правило предка інше)."""
        if require_positive(amount, "amount") > self._balance + self._limit:
            raise ValueError(INSUFFICIENT_FUNDS)
        self._balance -= amount


if __name__ == "__main__":
    savings, checking = SavingsAccount(1000, 5), CheckingAccount(100, 50)
    savings.add_interest()
    checking.withdraw(130)
    print(savings.balance, checking.balance)  # 1050.0 -30
    print(isinstance(savings, Account), isinstance(checking, SavingsAccount))
    # True False
