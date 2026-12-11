"""Задача 8.4: Employee і Team (агрегація «багато до багатьох»)."""
from validators import require_non_negative, require_text


class Employee:
    """Працівник; може входити до кількох команд.

    Зв'язок: агрегація — працівник існує незалежно від команд.
    """

    def __init__(self, name, salary):
        """Створити працівника із зарплатою salary >= 0."""
        self._name = require_text(name, "name")
        self._salary = require_non_negative(salary, "salary")
        self._teams = []

    @property
    def name(self):
        """Ім'я працівника."""
        return self._name

    @property
    def salary(self):
        """Зарплата."""
        return self._salary

    @property
    def teams(self):
        """Команди працівника (кортеж, лише для читання)."""
        return tuple(self._teams)

    def _join(self, team):
        """Службовий: викликається лише з Team.add_member."""
        self._teams.append(team)

    def _leave(self, team):
        """Службовий: викликається лише з Team.remove_member."""
        self._teams.remove(team)


class Team:
    """Команда; підтримує обидва боки зв'язку з працівниками.

    Зв'язок: агрегація — команда не володіє працівниками.
    """

    def __init__(self, name):
        """Створити порожню команду."""
        self._name = require_text(name, "name")
        self._members = []

    @property
    def name(self):
        """Назва команди."""
        return self._name

    @property
    def members(self):
        """Учасники (кортеж, лише для читання)."""
        return tuple(self._members)

    def add_member(self, employee):
        """Додати працівника; повторне додавання — ValueError."""
        if not isinstance(employee, Employee):
            raise TypeError("employee має бути Employee")
        if employee in self._members:
            raise ValueError("працівник уже в команді")
        self._members.append(employee)
        employee._join(self)

    def remove_member(self, employee):
        """Вилучити працівника; якщо його немає — ValueError."""
        if employee not in self._members:
            raise ValueError("працівника немає в команді")
        self._members.remove(employee)
        employee._leave(self)

    def total_salary(self):
        """Сума зарплат усіх учасників."""
        return sum(member.salary for member in self._members)
