"""Задача 11.10 (частина 2): сервіс, абстракції та фейки."""
from abc import ABC, abstractmethod

from registration import ValidationError, Validator


class UserRepository(ABC):
    """Абстракція сховища користувачів."""

    @abstractmethod
    def save(self, user):
        """Зберегти користувача."""

    @abstractmethod
    def exists(self, email):
        """True, якщо email уже зареєстровано."""


class Notifier(ABC):
    """Абстракція сповіщення."""

    @abstractmethod
    def send(self, recipient, message):
        """Надіслати message адресату recipient."""


class InMemoryUserRepository(UserRepository):
    """Сховище в пам'яті (фейк для тестів)."""

    def __init__(self):
        """Створити порожнє сховище."""
        self.users = {}

    def save(self, user):
        """Зберегти за email."""
        self.users[user.email] = user

    def exists(self, email):
        """Чи є такий email."""
        return email in self.users


class FakeNotifier(Notifier):
    """Підставний сповіщувач."""

    def __init__(self):
        """Створити порожню скриньку."""
        self.sent = []

    def send(self, recipient, message):
        """Запам'ятати повідомлення."""
        self.sent.append((recipient, message))


class UniqueEmailRule(Validator):
    """Email ще не зайнятий; залежить від абстракції UserRepository."""

    def __init__(self, repository):
        """Прийняти сховище."""
        self._repository = repository

    def validate(self, user):
        """Перевірити унікальність email."""
        if self._repository.exists(user.email):
            raise ValidationError("email", "уже зайнятий")


class RegistrationService:
    """Реєстрація: перевірити правила → зберегти → сповістити.

    Нові правила додаються у список validators без зміни сервісу.
    """

    def __init__(self, validators, repository, notifier):
        """Прийняти правила, сховище та сповіщувач."""
        self._validators = list(validators)
        self._repository = repository
        self._notifier = notifier

    def register(self, user):
        """Зареєструвати користувача або кинути ValidationError."""
        for rule in self._validators:
            rule.validate(user)
        self._repository.save(user)
        self._notifier.send(user.email, f"Вітаємо, {user.name}!")
