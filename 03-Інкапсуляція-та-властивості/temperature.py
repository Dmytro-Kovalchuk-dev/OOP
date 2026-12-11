"""Задача 3.2: температура з валідацією та обчислюваною властивістю."""
from validators import require_number

ABSOLUTE_ZERO_C = -273.15


class Temperature:
    """Температура зі шкалами Цельсія та Фаренгейта.

    Внутрішньо зберігається лише Цельсій; Фаренгейт обчислюється.
    Температура нижча за абсолютний нуль (-273.15 °C) неприпустима.
    """

    def __init__(self, celsius=0):
        """Створити температуру в градусах Цельсія."""
        self.celsius = celsius

    @property
    def celsius(self):
        """Температура в градусах Цельсія."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if require_number(value, "celsius") < ABSOLUTE_ZERO_C:
            raise ValueError("температура нижча за абсолютний нуль")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Температура в градусах Фаренгейта (читання й запис)."""
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (require_number(value, "fahrenheit") - 32) * 5 / 9


if __name__ == "__main__":
    a, b = Temperature(100), Temperature()
    b.fahrenheit = 212
    print(a.celsius, a.fahrenheit)  # 100 212.0
    print(b.celsius, b.fahrenheit)  # 100.0 212.0
    try:
        a.celsius = -300
    except ValueError as error:
        print("Помилка:", error, "| celsius =", a.celsius)
