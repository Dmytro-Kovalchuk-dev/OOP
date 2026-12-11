"""Задача 10.2: незмінний Money."""
from dataclasses import dataclass

from validators import require_non_negative, require_text

CURRENCY_LENGTH = 3


@dataclass(frozen=True)
class Money:
    """Сума в певній валюті. frozen=True: незмінний і хешований."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        require_non_negative(self.amount, "amount")
        code = require_text(self.currency, "currency")
        if (len(code) != CURRENCY_LENGTH or not code.isalpha()
                or not code.isupper()):
            raise ValueError("currency: три великі літери, напр. UAH")

    def add(self, other):
        """Новий Money із сумою двох; різні валюти — ValueError."""
        if not isinstance(other, Money):
            raise TypeError("other має бути Money")
        if other.currency != self.currency:
            raise ValueError("різні валюти")
        return Money(self.amount + other.amount, self.currency)
