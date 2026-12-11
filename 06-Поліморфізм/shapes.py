"""Задача 6.1: фігури та функції, що знають лише area() і perimeter()."""
import math

from validators import require_positive

EMPTY_MESSAGE = "список фігур порожній"


class Shape:
    """Фігура зі спільним інтерфейсом area() і perimeter()."""

    def area(self):
        """Площа; реалізує нащадок."""
        raise NotImplementedError("area() має реалізувати нащадок")

    def perimeter(self):
        """Периметр; реалізує нащадок."""
        raise NotImplementedError("perimeter() має реалізувати нащадок")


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


class Rectangle(Shape):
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


class Triangle(Shape):
    """Трикутник за трьома сторонами (нерівність трикутника — строга)."""

    def __init__(self, a, b, c):
        """Створити трикутник; вироджений дає ValueError."""
        sides = [require_positive(s, "side") for s in (a, b, c)]
        if sum(sorted(sides)[:2]) <= max(sides):
            raise ValueError("сторони не утворюють трикутник")
        self.a, self.b, self.c = sides

    def perimeter(self):
        """Сума сторін."""
        return self.a + self.b + self.c

    def area(self):
        """Площа за формулою Герона."""
        half = self.perimeter() / 2
        product = half * (half - self.a) * (half - self.b) * (half - self.c)
        return math.sqrt(product)


def total_area(shapes):
    """Сумарна площа фігур (порожній список — 0)."""
    return sum(shape.area() for shape in shapes)


def largest(shapes):
    """Фігура з найбільшою площею; порожній список — ValueError."""
    items = list(shapes)
    if not items:
        raise ValueError(EMPTY_MESSAGE)
    return max(items, key=lambda shape: shape.area())


def sorted_by_area(shapes, reverse=False):
    """Нова послідовність фігур, відсортована за площею."""
    return sorted(shapes, key=lambda shape: shape.area(), reverse=reverse)


if __name__ == "__main__":
    figures = [Rectangle(3, 4), Circle(1), Triangle(3, 4, 5)]
    print(round(total_area(figures), 2))  # 21.14
    print(type(largest(figures)).__name__)  # Rectangle
    print([round(s.area(), 2) for s in sorted_by_area(figures)])
    # [3.14, 6.0, 12]
