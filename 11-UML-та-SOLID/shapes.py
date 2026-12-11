"""Задача 11.6 — LSP: незмінні фігури без хибного наслідування."""
from abc import ABC, abstractmethod

from validators import require_positive

STRETCH_WIDTH, STRETCH_HEIGHT = 5, 4


class Shape(ABC):
    """Незмінна фігура. Будь-яку Shape можна підставити, де є Shape."""

    @abstractmethod
    def area(self):
        """Площа."""


class Rectangle(Shape):
    """Незмінний прямокутник."""

    def __init__(self, width, height):
        """Створити прямокутник із додатними сторонами."""
        self._width = require_positive(width, "width")
        self._height = require_positive(height, "height")

    @property
    def width(self):
        """Ширина."""
        return self._width

    @property
    def height(self):
        """Висота."""
        return self._height

    def area(self):
        """Площа."""
        return self._width * self._height

    def resized(self, width, height):
        """Новий прямокутник із іншими сторонами."""
        return Rectangle(width, height)


class Square(Shape):
    """Незмінний квадрат. Не нащадок Rectangle: у нього одна сторона."""

    def __init__(self, side):
        """Створити квадрат."""
        self._side = require_positive(side, "side")

    @property
    def side(self):
        """Сторона."""
        return self._side

    def area(self):
        """Площа."""
        return self._side * self._side

    def resized(self, side):
        """Новий квадрат."""
        return Square(side)


def stretch(rect):
    """Повертає прямокутник 5×4; очікувана площа 20 завжди справджується."""
    if not isinstance(rect, Rectangle):
        raise TypeError("stretch працює з Rectangle")
    return rect.resized(STRETCH_WIDTH, STRETCH_HEIGHT)


def total_area(shapes):
    """Сума площ будь-яких фігур (підстановка Shape)."""
    return sum(shape.area() for shape in shapes)
