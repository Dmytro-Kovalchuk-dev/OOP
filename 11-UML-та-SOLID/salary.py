"""Задача 11.9 (частина 1): дані працівника та стратегії зарплати."""
from abc import ABC, abstractmethod
from dataclasses import dataclass

from validators import require_non_negative, require_text

DEVELOPER_FACTOR = 1.5
MANAGER_BONUS = 1000
INTERN_FACTOR = 0.5


@dataclass(frozen=True)
class Employee:
    """Лише дані працівника: ім'я, посада, базова ставка."""

    name: str
    position: str
    base_salary: float

    def __post_init__(self):
        require_text(self.name, "name")
        require_text(self.position, "position")
        require_non_negative(self.base_salary, "base_salary")


class SalaryStrategy(ABC):
    """Стратегія розрахунку зарплати."""

    @abstractmethod
    def calculate(self, base):
        """Зарплата за базовою ставкою."""


class DeveloperSalary(SalaryStrategy):
    """Розробник: ставка × 1.5."""

    def calculate(self, base):
        """Зарплата розробника."""
        return base * DEVELOPER_FACTOR


class ManagerSalary(SalaryStrategy):
    """Менеджер: ставка + фіксований бонус."""

    def calculate(self, base):
        """Зарплата менеджера."""
        return base + MANAGER_BONUS


class InternSalary(SalaryStrategy):
    """Стажист: половина ставки."""

    def calculate(self, base):
        """Зарплата стажиста."""
        return base * INTERN_FACTOR
