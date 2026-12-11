"""Задача 11.10 (частина 1): модель користувача та правила."""
from abc import ABC, abstractmethod
from dataclasses import dataclass

MIN_PASSWORD = 8


class ValidationError(ValueError):
    """Правило не пройдено; rule — назва правила."""

    def __init__(self, rule, message):
        super().__init__(f"{rule}: {message}")
        self.rule = rule
        self.message = message


@dataclass(frozen=True)
class User:
    """Дані користувача для реєстрації."""

    name: str
    email: str
    password: str


class Validator(ABC):
    """Правило перевірки. Усі правила взаємозамінні (LSP)."""

    @abstractmethod
    def validate(self, user):
        """Кинути ValidationError, якщо користувач не підходить."""


class NameRule(Validator):
    """Ім'я не порожнє."""

    def validate(self, user):
        """Перевірити ім'я."""
        if not user.name.strip():
            raise ValidationError("name", "порожнє ім'я")


class EmailRule(Validator):
    """Email містить «@»."""

    def validate(self, user):
        """Перевірити email."""
        if "@" not in user.email:
            raise ValidationError("email", "потрібен символ «@»")


class PasswordRule(Validator):
    """Пароль не коротший за MIN_PASSWORD символів."""

    def validate(self, user):
        """Перевірити довжину пароля."""
        if len(user.password) < MIN_PASSWORD:
            raise ValidationError(
                "password", f"мінімум {MIN_PASSWORD} символів")
