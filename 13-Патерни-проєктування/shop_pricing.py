"""Задача 13.10 (частина 2): знижки (Strategy) і пакування (Decorator)."""
from abc import ABC, abstractmethod

from validators import require_non_negative

FULL = 100


class Discount(ABC):
    """Strategy: як змінити суму кошика."""

    @abstractmethod
    def apply(self, amount):
        """Сума після знижки."""


class NoDiscount(Discount):
    """Без знижки."""

    def apply(self, amount):
        """Та сама сума."""
        return amount


class PercentOff(Discount):
    """Знижка у відсотках."""

    def __init__(self, percent):
        """Задати відсоток 0..100."""
        if not 0 <= require_non_negative(percent, "percent") <= FULL:
            raise ValueError("percent має бути від 0 до 100")
        self._percent = percent

    def apply(self, amount):
        """Сума мінус відсоток."""
        return amount * (FULL - self._percent) / FULL


class GiftWrap(Discount):
    """Decorator над будь-якою знижкою: додає вартість пакування."""

    def __init__(self, inner, fee):
        """Обгорнути знижку; fee — вартість пакування >= 0."""
        if not isinstance(inner, Discount):
            raise TypeError("inner має бути Discount")
        self._inner = inner
        self._fee = require_non_negative(fee, "fee")

    def apply(self, amount):
        """Сума після внутрішньої знижки плюс пакування."""
        return self._inner.apply(amount) + self._fee
