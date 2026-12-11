"""Задача 13.10 (частина 3): Cart (Observer) і події."""
from abc import ABC, abstractmethod
from dataclasses import dataclass

from shop_pricing import Discount, NoDiscount
from shop_products import Product


@dataclass(frozen=True)
class CartEvent:
    """Подія кошика: kind — «added» або «removed»."""

    kind: str
    product: Product


class CartListener(ABC):
    """Observer: отримує події кошика."""

    @abstractmethod
    def on_event(self, event):
        """Обробити подію."""


class Cart:
    """Subject: кошик, що сповіщає слухачів про зміни."""

    def __init__(self, discount=None):
        """Створити порожній кошик (без знижки за замовчуванням)."""
        self._items, self._listeners = [], []
        self._discount = NoDiscount()
        if discount is not None:
            self.set_discount(discount)

    def set_discount(self, discount):
        """Замінити стратегію знижки."""
        if not isinstance(discount, Discount):
            raise TypeError("discount має бути Discount")
        self._discount = discount

    def subscribe(self, listener):
        """Підписати слухача."""
        if not isinstance(listener, CartListener):
            raise TypeError("listener має бути CartListener")
        self._listeners.append(listener)

    def unsubscribe(self, listener):
        """Відписати слухача (якщо його немає — ValueError)."""
        self._listeners.remove(listener)

    def add(self, product):
        """Додати товар і сповістити."""
        if not isinstance(product, Product):
            raise TypeError("product має бути Product")
        self._items.append(product)
        self._notify("added", product)

    def remove(self, product):
        """Вилучити один екземпляр товару; немає — ValueError."""
        self._items.remove(product)
        self._notify("removed", product)

    def items(self):
        """Товари в кошику (кортеж)."""
        return tuple(self._items)

    def total(self):
        """Сума з ПДВ після знижки; порожній кошик коштує 0."""
        if not self._items:
            return 0
        gross = sum(item.gross() for item in self._items)
        return round(self._discount.apply(gross), 2)

    def _notify(self, kind, product):
        for listener in list(self._listeners):
            listener.on_event(CartEvent(kind, product))
