"""Задача 2.8: особа з іменем та прізвищем."""
from validators import require_text

FULL_NAME_PARTS = 2


class Person:
    """Особа з іменем і прізвищем."""

    def __init__(self, first_name, last_name):
        """Створити особу; порожні імена не допускаються."""
        self.first_name = require_text(first_name, "first_name").strip()
        self.last_name = require_text(last_name, "last_name").strip()

    @classmethod
    def from_full_name(cls, full_name):
        """Створити особу з рядка "Ім'я Прізвище"."""
        parts = require_text(full_name, "full_name").split()
        if len(parts) != FULL_NAME_PARTS:
            raise ValueError("очікується рядок виду «Ім'я Прізвище»")
        return cls(*parts)

    def full_name(self):
        """Повне ім'я: «Ім'я Прізвище»."""
        return f"{self.first_name} {self.last_name}"

    def initials(self):
        """Ініціали у форматі «І.К.»."""
        return f"{self.first_name[0].upper()}.{self.last_name[0].upper()}."


if __name__ == "__main__":
    a = Person("Олена", "Шевченко")
    b = Person.from_full_name("Іван Коваль")
    c = Person.from_full_name("  петро   мельник ")
    for person in (a, b, c):
        print(person.full_name(), person.initials())
    # Олена Шевченко О.Ш. / Іван Коваль І.К. / петро мельник П.М.
