"""Задача 3.1: банківський рахунок із захищеним балансом."""
from validators import require_non_negative, require_positive, require_text

DEPOSIT = "deposit"
WITHDRAW = "withdraw"


class BankAccount:
    """Рахунок із власником і балансом, який не можна змінити напряму.

    Баланс змінюють лише deposit і withdraw; він ніколи не буває
    від'ємним. Кожна успішна операція потрапляє в історію.
    """

    def __init__(self, owner, balance=0):
        """Створити рахунок із початковим балансом (>= 0)."""
        self._owner = require_text(owner, "owner").strip()
        self._balance = require_non_negative(balance, "balance")
        self._history = []

    @property
    def owner(self):
        """Власник рахунку (лише читання)."""
        return self._owner

    @property
    def balance(self):
        """Поточний баланс (лише читання)."""
        return self._balance

    def deposit(self, amount):
        """Покласти на рахунок додатну суму."""
        self._balance += require_positive(amount, "amount")
        self._history.append((DEPOSIT, amount))

    def withdraw(self, amount):
        """Зняти суму; більше за баланс зняти не можна (ValueError)."""
        if require_positive(amount, "amount") > self._balance:
            raise ValueError("недостатньо коштів на рахунку")
        self._balance -= amount
        self._history.append((WITHDRAW, amount))

    def history(self):
        """Копія списку операцій: [(вид, сума), ...]."""
        return list(self._history)


if __name__ == "__main__":
    a, b = BankAccount("Іван", 100), BankAccount("Олена")
    a.deposit(50)
    a.withdraw(30)
    a.history().clear()  # змінюється лише копія
    print(a.balance, b.balance)  # 120 0
    print(a.history())  # [('deposit', 50), ('withdraw', 30)]
