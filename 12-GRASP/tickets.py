"""Задача 12.6 — GRASP: Polymorphism (ціна без if за типом)."""
from abc import ABC, abstractmethod

from validators import require_int, require_non_negative

CHILD_RATE = 0.5
SENIOR_RATE = 0.7
GROUP_DISCOUNT = 0.1


class Ticket(ABC):
    """Квиток. Polymorphism: кожен тип сам знає свою ціну."""

    @abstractmethod
    def price(self, base):
        """Ціна квитка за базовою."""


class Adult(Ticket):
    """Дорослий: повна ціна."""

    def price(self, base):
        """Базова ціна."""
        return base


class Child(Ticket):
    """Дитячий: 50 % від базової ціни."""

    def price(self, base):
        """Половина базової."""
        return base * CHILD_RATE


class Senior(Ticket):
    """Пільговий: 70 % від базової ціни."""

    def price(self, base):
        """70 % базової."""
        return base * SENIOR_RATE


class Group(Ticket):
    """Група з size осіб зі знижкою 10 % (новий тип без змін total)."""

    def __init__(self, size):
        """Створити групу з size > 0 осіб."""
        if require_int(size, "size") <= 0:
            raise ValueError("size має бути додатним")
        self._size = size

    def price(self, base):
        """Ціна всієї групи."""
        return base * self._size * (1 - GROUP_DISCOUNT)


def total(tickets, base):
    """Сума цін квитків; про типи квитків нічого не знає."""
    require_non_negative(base, "base")
    return round(sum(ticket.price(base) for ticket in tickets), 2)
