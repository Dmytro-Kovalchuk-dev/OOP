"""Задача 2.3: проста дата (рік, місяць, день)."""
import re

from validators import require_in_range, require_int, require_text

MIN_YEAR = 1
MONTHS_IN_YEAR = 12
FEBRUARY = 2
DAYS_IN_MONTH = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
DATE_PATTERN = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


class Date:
    """Календарна дата з перевіркою коректності (грегоріанський календар)."""

    def __init__(self, year, month, day):
        """Створити дату; некоректні значення дають ValueError."""
        self.year = require_int(year, "year")
        if self.year < MIN_YEAR:
            raise ValueError(f"year має бути не менше {MIN_YEAR}")
        self.month = require_int(month, "month")
        require_in_range(self.month, (1, MONTHS_IN_YEAR), "month")
        self.day = require_int(day, "day")
        require_in_range(self.day, (1, self.days_in_month()), "day")

    @classmethod
    def from_string(cls, text):
        """Створити дату з рядка формату РРРР-ММ-ДД."""
        match = DATE_PATTERN.fullmatch(require_text(text, "text").strip())
        if match is None:
            raise ValueError("очікується формат РРРР-ММ-ДД")
        return cls(*(int(part) for part in match.groups()))

    @staticmethod
    def is_leap(year):
        """Чи є рік високосним."""
        require_int(year, "year")
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(self):
        """Кількість днів у місяці цієї дати."""
        if self.month == FEBRUARY and Date.is_leap(self.year):
            return DAYS_IN_MONTH[FEBRUARY - 1] + 1
        return DAYS_IN_MONTH[self.month - 1]

    def __str__(self):
        """Дата у форматі РРРР-ММ-ДД."""
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"


if __name__ == "__main__":
    a = Date(2024, 2, 10)
    b = Date.from_string("2023-02-10")
    c = Date.from_string("2000-12-31")
    print(a, a.days_in_month())  # 2024-02-10 29
    print(b, b.days_in_month())  # 2023-02-10 28
    print(c, c.days_in_month())  # 2000-12-31 31
    print(Date.is_leap(1900), Date.is_leap(2000))  # False True
