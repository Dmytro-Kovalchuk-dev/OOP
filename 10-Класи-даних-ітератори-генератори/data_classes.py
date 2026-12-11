"""Задача 10.1: Point (order=True) і Student."""
from dataclasses import dataclass, field

from validators import require_number, require_text

DEFAULT_GROUP = "КН-21"


@dataclass(order=True)
class Point:
    """Точка на площині. order=True: порівняння за парою (x, y)."""

    x: float
    y: float

    def __post_init__(self):
        require_number(self.x, "x")
        require_number(self.y, "y")


@dataclass
class Student:
    """Студент. Список оцінок у кожного свій (default_factory)."""

    name: str
    group: str = DEFAULT_GROUP
    grades: list = field(default_factory=list)

    def __post_init__(self):
        require_text(self.name, "name")
        require_text(self.group, "group")

    def average(self):
        """Середня оцінка; 0.0, якщо оцінок ще немає."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
