"""Задача 7.1: абстрактна фігура та її реалізації."""
import math
from abc import ABC, abstractmethod

from validators import require_positive


class Shape(ABC):
    """Абстрактна фігура: area() і perimeter() — у нащадках.

    describe() спільний і спирається лише на абстрактний інтерфейс.
    """

    @abstractmethod
    def area(self):
        """Площа фігури."""

    @abstractmethod
    def perimeter(self):
        """Периметр фігури."""

    def describe(self):
        """Назва класу, площа й периметр."""
        name = type(self).__name__
        area, perimeter = self.area(), self.perimeter()
        return f"{name}: площа {area:.2f}, периметр {perimeter:.2f}"


class Rect(Shape):
    """Прямокутник із додатними сторонами."""

    def __init__(self, width, height):
        """Створити прямокутник."""
        self.width = require_positive(width, "width")
        self.height = require_positive(height, "height")

    def area(self):
        """Площа прямокутника."""
        return self.width * self.height

    def perimeter(self):
        """Периметр прямокутника."""
        return 2 * (self.width + self.height)


class Circle(Shape):
    """Коло з додатним радіусом."""

    def __init__(self, radius):
        """Створити коло."""
        self.radius = require_positive(radius, "radius")

    def area(self):
        """Площа кола."""
        return math.pi * self.radius ** 2

    def perimeter(self):
        """Довжина кола."""
        return 2 * math.pi * self.radius


if __name__ == "__main__":
    for shape in (Rect(3, 4), Circle(1)):
        print(shape.describe())
    try:
        Shape()
    except TypeError as error:
        print("Помилка:", error)
