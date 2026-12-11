"""Задача 2.1: працівник із лічильником створених об'єктів."""
from validators import require_non_negative, require_text

DEFAULT_SALARY = 10000
PERCENT = 100


class Employee:
    """Працівник з ім'ям і зарплатою.

    Атрибут класу count рахує, скільки працівників створено.
    """

    count = 0

    def __init__(self, name, salary=DEFAULT_SALARY):
        """Створити працівника; зарплата за замовчуванням 10000."""
        self.name = require_text(name, "name")
        self.salary = require_non_negative(salary, "salary")
        Employee.count += 1

    def raise_salary(self, percent):
        """Підвищити зарплату на percent відсотків (percent >= 0)."""
        require_non_negative(percent, "percent")
        self.salary += self.salary * percent / PERCENT


if __name__ == "__main__":
    a = Employee("Іван")
    b = Employee("Олена", 25000)
    c = Employee("Петро", 12000)
    a.raise_salary(10)
    b.raise_salary(0)
    print(a.salary, b.salary, c.salary)  # 11000.0 25000 12000
    print("Створено працівників:", Employee.count)  # 3
