"""Задача 5.3: працівники та фонд оплати праці."""
from validators import require_non_negative, require_text

LEVEL_ALLOWANCE = {"junior": 0, "middle": 2000, "senior": 5000}
DEFAULT_LEVEL = "junior"


class Employee:
    """Працівник з ім'ям і ставкою; pay() — нарахування за місяць."""

    def __init__(self, name, rate):
        """Створити працівника; ставка не може бути від'ємною."""
        self.name = require_text(name, "name").strip()
        self.rate = require_non_negative(rate, "rate")

    def pay(self):
        """Нарахування: лише ставка."""
        return self.rate


class Manager(Employee):
    """Менеджер: ставка плюс бонус."""

    def __init__(self, name, rate, bonus=0):
        """Створити менеджера з бонусом (>= 0)."""
        super().__init__(name, rate)
        self.bonus = require_non_negative(bonus, "bonus")

    def pay(self):
        """Ставка (з предка) плюс бонус."""
        return super().pay() + self.bonus


class Developer(Employee):
    """Розробник: ставка плюс надбавка за рівень."""

    def __init__(self, name, rate, level=DEFAULT_LEVEL):
        """Створити розробника; рівень: junior, middle або senior."""
        super().__init__(name, rate)
        if level not in LEVEL_ALLOWANCE:
            options = list(LEVEL_ALLOWANCE)
            raise ValueError(f"level має бути одним із {options}")
        self.level = level

    def pay(self):
        """Ставка (з предка) плюс надбавка за рівень."""
        return super().pay() + LEVEL_ALLOWANCE[self.level]


def total_payroll(employees):
    """Сума нарахувань усіх працівників зі списку (порожній — 0)."""
    total = 0
    for employee in employees:
        if not isinstance(employee, Employee):
            raise TypeError("список має містити лише Employee та нащадків")
        total += employee.pay()
    return total


if __name__ == "__main__":
    staff = [Employee("Іван", 10000), Manager("Олена", 20000, 5000),
             Developer("Петро", 15000, "senior")]
    print([person.pay() for person in staff])  # [10000, 25000, 20000]
    print(total_payroll(staff), total_payroll([]))  # 55000 0
