"""Задача 8.8 (частина 1): компоненти та Entity."""
from validators import (require_non_negative, require_positive,
                        require_text)


class Component:
    """Базовий клас компонента, який можна додати до Entity."""


class Health(Component):
    """Здоров'я: поточне значення, шкода."""

    def __init__(self, hp):
        """Створити здоров'я hp > 0."""
        self._hp = require_positive(hp, "hp")

    @property
    def hp(self):
        """Поточне здоров'я."""
        return self._hp

    @property
    def alive(self):
        """True, якщо hp більше нуля."""
        return self._hp > 0

    def take_damage(self, amount):
        """Зменшити hp (не нижче нуля); повернути реальну втрату."""
        lost = min(self._hp, require_non_negative(amount, "amount"))
        self._hp -= lost
        return lost


class Mover(Component):
    """Здатність рухатися з певною швидкістю."""

    def __init__(self, speed):
        """Створити рушія зі швидкістю speed > 0."""
        self._speed = require_positive(speed, "speed")
        self._position = 0

    @property
    def position(self):
        """Поточна позиція."""
        return self._position

    def move(self, steps):
        """Пересунутися на steps кроків уперед."""
        steps = require_non_negative(steps, "steps")
        self._position += self._speed * steps


class Attacker(Component):
    """Здатність завдавати шкоди."""

    def __init__(self, damage):
        """Створити атакувальника з шкодою damage > 0."""
        self._damage = require_positive(damage, "damage")

    @property
    def damage(self):
        """Шкода за удар."""
        return self._damage


class Entity:
    """Ігровий об'єкт, складений із компонентів.

    Зв'язок: композиція. Компоненти створюються разом із об'єктом
    (у конструкторах Orc, Tower, Rock) і не ділять між об'єктами.
    """

    def __init__(self, name, components):
        """Зібрати об'єкт; два компоненти одного типу — ValueError."""
        self._name = require_text(name, "name")
        self._parts = {}
        for part in components:
            if not isinstance(part, Component):
                raise TypeError("очікується Component")
            if type(part) in self._parts:
                raise ValueError("дубль компонента")
            self._parts[type(part)] = part

    @property
    def name(self):
        """Назва об'єкта."""
        return self._name

    def get(self, kind):
        """Повернути компонент типу kind або None."""
        return self._parts.get(kind)
