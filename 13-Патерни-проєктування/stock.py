"""Задача 13.7 (частина 1): Subject патерну Observer."""
from abc import ABC, abstractmethod

from validators import require_positive, require_text


class Observer(ABC):
    """Observer: отримує сповіщення про зміну ціни."""

    @abstractmethod
    def update(self, symbol, price):
        """Викликається при новій ціні."""


class Stock:
    """Subject: акція, що сповіщає підписників при зміні ціни."""

    def __init__(self, symbol, price):
        """Створити акцію з початковою ціною > 0."""
        self._symbol = require_text(symbol, "symbol")
        self._price = require_positive(price, "price")
        self._observers = []

    @property
    def price(self):
        """Поточна ціна."""
        return self._price

    def attach(self, observer):
        """Підписати спостерігача (двічі — ValueError)."""
        if not isinstance(observer, Observer):
            raise TypeError("observer має бути Observer")
        if any(item is observer for item in self._observers):
            raise ValueError("уже підписаний")
        self._observers.append(observer)

    def detach(self, observer):
        """Відписати спостерігача (якщо не підписаний — ValueError)."""
        if not any(item is observer for item in self._observers):
            raise ValueError("не підписаний")
        self._observers = [o for o in self._observers if o is not observer]

    def set_price(self, price):
        """Змінити ціну й сповістити всіх підписників."""
        self._price = require_positive(price, "price")
        for observer in list(self._observers):
            observer.update(self._symbol, price)
