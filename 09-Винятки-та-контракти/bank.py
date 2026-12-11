"""Задача 9.1: ієрархія BankError і рахунок Account."""
from validators import require_non_negative, require_positive


class BankError(Exception):
    """Базова помилка банківських операцій."""


class InsufficientFundsError(BankError):
    """Недостатньо коштів: balance — наявно, needed — потрібно."""

    def __init__(self, balance, needed):
        super().__init__(
            f"недостатньо коштів: є {balance}, потрібно {needed}")
        self.balance = balance
        self.needed = needed


class AccountClosedError(BankError):
    """Операція над закритим рахунком; operation — назва операції."""

    def __init__(self, operation):
        super().__init__(f"рахунок закрито, операція «{operation}» "
                         "неможлива")
        self.operation = operation


class Account:
    """Банківський рахунок із поповненням, зняттям і закриттям."""

    def __init__(self, balance=0):
        """Створити відкритий рахунок із початковим балансом >= 0."""
        self._balance = require_non_negative(balance, "balance")
        self._closed = False

    @property
    def balance(self):
        """Поточний баланс."""
        return self._balance

    @property
    def closed(self):
        """True, якщо рахунок закрито."""
        return self._closed

    def _ensure_open(self, operation):
        if self._closed:
            raise AccountClosedError(operation)

    def deposit(self, amount):
        """Покласти amount > 0 на рахунок."""
        self._ensure_open("deposit")
        self._balance += require_positive(amount, "amount")

    def withdraw(self, amount):
        """Зняти amount > 0; InsufficientFundsError, якщо не вистачає."""
        self._ensure_open("withdraw")
        require_positive(amount, "amount")
        if amount > self._balance:
            raise InsufficientFundsError(self._balance, amount)
        self._balance -= amount

    def close(self):
        """Закрити рахунок (повторне закриття — AccountClosedError)."""
        self._ensure_open("close")
        self._closed = True
