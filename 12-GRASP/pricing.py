"""Задача 12.10 (частина 1): правила ціни PriceRule."""
from abc import ABC, abstractmethod

from validators import require_positive

VIP_FACTOR = 1.5


class PriceRule(ABC):
    """Правило ціни (Polymorphism + Protected Variations): сеанс
    не знає, за якою формулою рахується ціна місця."""

    def __init__(self, base_price):
        """Запам'ятати базову ціну > 0."""
        self._base_price = require_positive(base_price, "base_price")

    @abstractmethod
    def price(self, seat):
        """Ціна місця seat."""


class Standard(PriceRule):
    """Стандарт: усі місця за базовою ціною."""

    def price(self, seat):
        """Базова ціна."""
        return self._base_price


class Vip(PriceRule):
    """VIP: базова ціна × 1.5."""

    def price(self, seat):
        """Підвищена ціна."""
        return self._base_price * VIP_FACTOR
