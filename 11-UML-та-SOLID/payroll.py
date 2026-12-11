"""Задача 11.9 (частина 2): репозиторій, форматувальник, Payroll."""
from abc import ABC, abstractmethod

from salary import Employee


class EmployeeRepository(ABC):
    """Абстракція збереження результатів розрахунку."""

    @abstractmethod
    def save(self, employee, salary):
        """Зберегти розрахунок."""


class MemoryEmployeeRepository(EmployeeRepository):
    """Зберігає розрахунки в пам'яті."""

    def __init__(self):
        """Створити порожнє сховище."""
        self.records = []

    def save(self, employee, salary):
        """Додати запис (ім'я, зарплата)."""
        self.records.append((employee.name, salary))


class PayslipFormatter:
    """Єдина відповідальність: текст розрахункового листа."""

    def format(self, employee, salary):
        """Розрахунковий лист одним рядком."""
        return (f"Розрахунковий лист: {employee.name} "
                f"({employee.position}) — {salary:.2f}")


class Payroll:
    """Оркеструє стратегії, репозиторій і форматувальник (SRP + OCP)."""

    def __init__(self, strategies, repository, formatter):
        """Прийняти таблицю «посада → SalaryStrategy» і помічників."""
        self._strategies = dict(strategies)
        self._repository = repository
        self._formatter = formatter

    def process(self, employee):
        """Порахувати, зберегти й повернути розрахунковий лист."""
        if not isinstance(employee, Employee):
            raise TypeError("employee має бути Employee")
        strategy = self._strategies.get(employee.position)
        if strategy is None:
            raise ValueError(f"невідома посада: {employee.position!r}")
        salary = strategy.calculate(employee.base_salary)
        self._repository.save(employee, salary)
        return self._formatter.format(employee, salary)
