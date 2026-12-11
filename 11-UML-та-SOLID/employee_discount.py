"""Задача 11.5: розширення — новий файл, старі не змінено."""
from discounts import PercentDiscount


class EmployeeDiscount(PercentDiscount):
    """Працівник: 30 %."""

    PERCENT = 30
