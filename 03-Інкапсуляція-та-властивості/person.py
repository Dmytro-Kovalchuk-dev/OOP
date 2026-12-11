"""Задача 3.3: особа з валідованими ім'ям і віком."""
from validators import require_in_range, require_int, require_text

MIN_AGE = 0
MAX_AGE = 150
ADULT_AGE = 18


class Person:
    """Особа з ім'ям (без пробілів по краях) і віком 0..150."""

    def __init__(self, name, age):
        """Створити особу; некоректні дані дають помилку."""
        self.name = name
        self.age = age

    @property
    def name(self):
        """Ім'я: непорожнє, пробіли по краях відкидаються."""
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "name").strip()

    @property
    def age(self):
        """Вік у повних роках: ціле число 0..150."""
        return self._age

    @age.setter
    def age(self, value):
        bounds = (MIN_AGE, MAX_AGE)
        self._age = require_in_range(require_int(value, "age"), bounds, "age")

    @property
    def is_adult(self):
        """Чи є особа повнолітньою, від 18 років (лише читання)."""
        return self._age >= ADULT_AGE


if __name__ == "__main__":
    a, b = Person("  Іван ", 17), Person("Олена", 30)
    print(repr(a.name), a.is_adult, b.is_adult)  # 'Іван' False True
    a.age = 18
    print(a.is_adult, b.age)  # True 30
