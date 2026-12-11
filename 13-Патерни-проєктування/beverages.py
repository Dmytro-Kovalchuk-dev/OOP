"""Задача 13.5: патерн Decorator (напої та добавки)."""
from abc import ABC, abstractmethod


class Beverage(ABC):
    """Спільний інтерфейс напоїв і добавок."""

    @abstractmethod
    def description(self):
        """Текстовий опис."""

    @abstractmethod
    def cost(self):
        """Ціна."""


class Espresso(Beverage):
    """Еспресо (базовий напій)."""

    def description(self):
        """Опис."""
        return "Еспресо"

    def cost(self):
        """Ціна."""
        return 50


class Tea(Beverage):
    """Чай (базовий напій)."""

    def description(self):
        """Опис."""
        return "Чай"

    def cost(self):
        """Ціна."""
        return 30


class AddOn(Beverage):
    """Decorator: огортає інший Beverage й додає назву та ціну.

    Підклас задає лише NAME і PRICE.
    """

    NAME = ""
    PRICE = 0

    def __init__(self, beverage):
        """Обгорнути напій."""
        if not isinstance(beverage, Beverage):
            raise TypeError("beverage має бути Beverage")
        self._beverage = beverage

    def description(self):
        """Опис обгорнутого напою плюс добавка."""
        return f"{self._beverage.description()}, {self.NAME}"

    def cost(self):
        """Ціна обгорнутого напою плюс добавка."""
        return self._beverage.cost() + self.PRICE


class Milk(AddOn):
    """Молоко."""

    NAME, PRICE = "молоко", 10


class Sugar(AddOn):
    """Цукор."""

    NAME, PRICE = "цукор", 5


class Caramel(AddOn):
    """Карамель."""

    NAME, PRICE = "карамель", 15
