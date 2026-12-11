"""Задача 12.5 — GRASP: High Cohesion (розбитий «клас-звалище»)."""
import re

from validators import require_int, require_number

MONTHS = 12
DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
FEBRUARY = 2


def _numbers(values):
    """Список чисел із перевіркою; порожній ввід — ValueError."""
    items = [require_number(v, "value") for v in values]
    if not items:
        raise ValueError("потрібне хоча б одне число")
    return items


class Stats:
    """Обчислює описову статистику числових послідовностей."""

    @staticmethod
    def mean(values):
        """Середнє арифметичне."""
        items = _numbers(values)
        return sum(items) / len(items)

    @staticmethod
    def median(values):
        """Медіана (для парної кількості — півсума середніх)."""
        items = sorted(_numbers(values))
        middle = len(items) // 2
        if len(items) % 2:
            return items[middle]
        return (items[middle - 1] + items[middle]) / 2


class TextTools:
    """Обробляє текстові рядки."""

    @staticmethod
    def slugify(text):
        """Рядок для URL: нижній регістр, слова через дефіс."""
        return re.sub(r"[\W_]+", "-", text.lower()).strip("-")

    @staticmethod
    def word_count(text):
        """Кількість слів, розділених пропусками."""
        return len(text.split())


class Calendar:
    """Відповідає на запитання про григоріанський календар."""

    @staticmethod
    def is_leap(year):
        """True для високосного року."""
        require_int(year, "year")
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @staticmethod
    def days_in_month(year, month):
        """Кількість днів у місяці (1..12)."""
        if require_int(month, "month") not in range(1, MONTHS + 1):
            raise ValueError("month має бути від 1 до 12")
        if month == FEBRUARY and Calendar.is_leap(year):
            return DAYS[month - 1] + 1
        return DAYS[month - 1]
