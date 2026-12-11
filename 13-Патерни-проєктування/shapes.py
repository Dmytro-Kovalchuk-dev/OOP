"""Задача 13.2 (частина 1): фігури, що їх створює фабрика."""
import math
from abc import ABC, abstractmethod

from validators import require_positive


class Shape(ABC):
    """Абстракція фігури: клієнти знають лише цей інтерфейс."""

    @abstractmethod
    def area(self):
        """Площа."""


class Circle(Shape):
    """Коло."""

    def __init__(self, radius):
        """Створити коло з радіусом > 0."""
        self._radius = require_positive(radius, "radius")

    def area(self):
        """Площа кола."""
        return math.pi * self._radius ** 2


class Rect(Shape):
    """Прямокутник."""

    def __init__(self, width, height):
        """Створити прямокутник."""
        self._width = require_positive(width, "width")
        self._height = require_positive(height, "height")

    def area(self):
        """Площа прямокутника."""
        return self._width * self._height


class Square(Shape):
    """Квадрат."""

    def __init__(self, side):
        """Створити квадрат."""
        self._side = require_positive(side, "side")

    def area(self):
        """Площа квадрата."""
        return self._side ** 2
