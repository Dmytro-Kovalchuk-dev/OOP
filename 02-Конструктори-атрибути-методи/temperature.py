"""Задача 2.2: температура з альтернативними конструкторами."""
import math

from validators import require_number

KELVIN_OFFSET = 273.15
ABSOLUTE_ZERO_C = -KELVIN_OFFSET


class Temperature:
    """Температура в градусах Цельсія (не нижча за абсолютний нуль)."""

    def __init__(self, celsius=0):
        """Створити температуру в градусах Цельсія."""
        require_number(celsius, "celsius")
        if not Temperature.is_valid(celsius):
            raise ValueError("температура нижча за абсолютний нуль")
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f):
        """Створити температуру зі шкали Фаренгейта."""
        return cls((require_number(f, "f") - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, k):
        """Створити температуру зі шкали Кельвіна."""
        return cls(require_number(k, "k") - KELVIN_OFFSET)

    @staticmethod
    def is_valid(c):
        """Чи є c коректною температурою Цельсія (>= -273.15)."""
        is_number = isinstance(c, (int, float)) and not isinstance(c, bool)
        return is_number and math.isfinite(c) and c >= ABSOLUTE_ZERO_C

    def to_fahrenheit(self):
        """Температура за Фаренгейтом."""
        return self.celsius * 9 / 5 + 32


if __name__ == "__main__":
    a = Temperature(25)
    b = Temperature.from_fahrenheit(212)
    c = Temperature.from_kelvin(0)
    print(a.celsius, b.celsius, c.celsius)  # 25 100.0 -273.15
    print(a.to_fahrenheit(), b.to_fahrenheit())  # 77.0 212.0
    print(Temperature.is_valid(-300), Temperature.is_valid(-273.15))
    # False True
