"""Задача 11.8 — DIP: сервіс залежить від абстракцій."""
from abc import ABC, abstractmethod

from validators import require_non_negative, require_int


class Order:
    """Замовлення: номер і сума."""

    def __init__(self, number, total):
        """Створити замовлення."""
        self.number = require_int(number, "number")
        self.total = require_non_negative(total, "total")


class OrderRepository(ABC):
    """Абстракція сховища замовлень."""

    @abstractmethod
    def save(self, order):
        """Зберегти замовлення."""


class Notifier(ABC):
    """Абстракція сповіщення."""

    @abstractmethod
    def send(self, message):
        """Надіслати повідомлення."""


class InMemoryRepository(OrderRepository):
    """Сховище в пам'яті (для тестів і демо)."""

    def __init__(self):
        """Створити порожнє сховище."""
        self.orders = []

    def save(self, order):
        """Запам'ятати замовлення."""
        self.orders.append(order)


class FakeNotifier(Notifier):
    """Підставний сповіщувач: запам'ятовує повідомлення."""

    def __init__(self):
        """Створити порожню скриньку."""
        self.messages = []

    def send(self, message):
        """Запам'ятати повідомлення."""
        self.messages.append(message)


class OrderService:
    """Сервіс замовлень. Реалізації (БД, SMTP) отримує ззовні."""

    def __init__(self, repository, notifier):
        """Прийняти абстракції сховища та сповіщувача."""
        if not isinstance(repository, OrderRepository):
            raise TypeError("repository має бути OrderRepository")
        if not isinstance(notifier, Notifier):
            raise TypeError("notifier має бути Notifier")
        self._repository, self._notifier = repository, notifier

    def place(self, order):
        """Зберегти замовлення й сповістити; повертає його номер."""
        self._repository.save(order)
        self._notifier.send(f"Замовлення №{order.number} прийнято")
        return order.number
