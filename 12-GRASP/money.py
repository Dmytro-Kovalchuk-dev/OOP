"""Задача 12.9 (частина 1): Money залежить лише від RateProvider."""
from dataclasses import dataclass

from rates import RateProvider
from validators import require_non_negative, require_text


@dataclass(frozen=True)
class Money:
    """Сума у валюті. Protected Variations: курс бере через інтерфейс
    RateProvider, тому зміна джерела курсів не зачіпає Money."""

    amount: float
    currency: str

    def __post_init__(self):
        require_non_negative(self.amount, "amount")
        require_text(self.currency, "currency")

    def convert(self, to, provider):
        """Нова сума в валюті to за курсом провайдера."""
        if not isinstance(provider, RateProvider):
            raise TypeError("provider має бути RateProvider")
        rate = provider.rate(self.currency, to)
        return Money(round(self.amount * rate, 2), to)
