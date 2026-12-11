"""Задача 10.9: Employee та функції обробки колекцій."""
import heapq
from dataclasses import dataclass

from validators import require_int, require_non_negative, require_text


@dataclass
class Employee:
    """Працівник: ім'я, відділ, зарплата."""

    name: str
    dept: str
    salary: float

    def __post_init__(self):
        require_text(self.name, "name")
        require_text(self.dept, "dept")
        require_non_negative(self.salary, "salary")


def sort_employees(items):
    """Новий список: відділи за алфавітом, у відділі — зарплата ↓."""
    return sorted(items, key=lambda e: (e.dept, -e.salary))


def group_by(items, key):
    """Словник «значення key(item) → список елементів»."""
    groups = {}
    for item in items:
        groups.setdefault(key(item), []).append(item)
    return groups


def top_n(items, n):
    """n працівників із найбільшою зарплатою (від більшої до меншої)."""
    if require_int(n, "n") < 0:
        raise ValueError("n не може бути від'ємним")
    return heapq.nlargest(n, items, key=lambda e: e.salary)


def dept_totals(items):
    """Словник «відділ → сума зарплат»."""
    return {dept: sum(e.salary for e in group)
            for dept, group in group_by(items, lambda e: e.dept).items()}
