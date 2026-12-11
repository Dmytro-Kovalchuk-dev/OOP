"""Задача 11.5 — OCP: знижки як стратегії."""
from abc import ABC, abstractmethod

from validators import require_non_negative

FULL = 100


class Discount(ABC):
    """Стратегія знижки."""

    @abstractmethod
    def apply(self, amount):
        """Ціна після знижки."""


class PercentDiscount(Discount):
    """Знижка у відсотках; PERCENT задає підклас."""

    PERCENT = 0

    def apply(self, amount):
        """Ціна після знижки PERCENT %."""
        return amount * (FULL - self.PERCENT) / FULL


class RegularDiscount(PercentDiscount):
    """Звичайний клієнт: без знижки."""


class VipDiscount(PercentDiscount):
    """VIP: 20 %."""

    PERCENT = 20


class StudentDiscount(PercentDiscount):
    """Студент: 10 %."""

    PERCENT = 10


def default_discounts():
    """Нова таблиця «тип клієнта → знижка» (її можна доповнювати)."""
    return {"regular": RegularDiscount(), "vip": VipDiscount(),
            "student": StudentDiscount()}


class PriceCalculator:
    """Рахує ціну за таблицею стратегій; нових типів не знає."""

    def __init__(self, discounts):
        """Прийняти таблицю «тип → Discount»."""
        self._discounts = dict(discounts)

    def price(self, kind, amount):
        """Ціна для типу клієнта; невідомий тип — ValueError."""
        require_non_negative(amount, "amount")
        if kind not in self._discounts:
            raise ValueError(f"невідомий тип клієнта: {kind!r}")
        return self._discounts[kind].apply(amount)
