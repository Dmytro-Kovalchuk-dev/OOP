"""Задача 4.2: звичайний дріб."""
import math
from functools import total_ordering

from validators import require_int


@total_ordering
class Fraction:
    """Незмінний дріб: завжди скорочений, знаменник додатний.

    Порівняння <=, >, >= генерує total_ordering з __eq__ і __lt__.
    """

    def __init__(self, numerator, denominator=1):
        """Створити дріб; знаменник 0 дає ValueError."""
        require_int(numerator, "numerator")
        if require_int(denominator, "denominator") == 0:
            raise ValueError("знаменник не може дорівнювати нулю")
        divisor = math.gcd(numerator, denominator)
        if denominator < 0:
            divisor = -divisor  # знак переходить до чисельника
        self._num = numerator // divisor
        self._den = denominator // divisor

    @property
    def numerator(self):
        """Чисельник (лише читання)."""
        return self._num

    @property
    def denominator(self):
        """Знаменник > 0 (лише читання)."""
        return self._den

    def __add__(self, other):
        """Сума дробів."""
        if not isinstance(other, Fraction):
            return NotImplemented
        top = self._num * other._den + other._num * self._den
        return Fraction(top, self._den * other._den)

    def __sub__(self, other):
        """Різниця дробів."""
        if not isinstance(other, Fraction):
            return NotImplemented
        top = self._num * other._den - other._num * self._den
        return Fraction(top, self._den * other._den)

    def __mul__(self, other):
        """Добуток дробів."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._num * other._num, self._den * other._den)

    def __truediv__(self, other):
        """Частка дробів; ділення на нуль — ZeroDivisionError."""
        if not isinstance(other, Fraction):
            return NotImplemented
        if other._num == 0:
            raise ZeroDivisionError("ділення на нульовий дріб")
        return Fraction(self._num * other._den, self._den * other._num)

    def __eq__(self, other):
        """Рівність (дроби скорочені, тож порівнюємо частини)."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return (self._num, self._den) == (other._num, other._den)

    def __lt__(self, other):
        """Менше (знаменники додатні, тож хрест-навхрест)."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._num * other._den < other._num * self._den

    def __float__(self):
        """Значення дробу як float."""
        return self._num / self._den

    def __hash__(self):
        """Хеш узгоджений з рівністю."""
        return hash((self._num, self._den))

    def __str__(self):
        """Вигляд 3/4 (або 3, якщо знаменник 1)."""
        if self._den == 1:
            return str(self._num)
        return f"{self._num}/{self._den}"

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Fraction({self._num}, {self._den})"


if __name__ == "__main__":
    a, b = Fraction(1, 2), Fraction(2, -6)
    print(a, b, a + b, a - b, a * b, a / b)  # 1/2 -1/3 1/6 5/6 -1/6 -3/2
    print(a > b, float(a), sorted([a, b, Fraction(0)]))
