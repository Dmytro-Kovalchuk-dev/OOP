"""Задача 3.8: студент із незмінним id та захищеними оцінками."""
from validators import (
    require_in_range, require_int, require_number, require_positive,
    require_text,
)

MIN_GRADE = 0
MAX_GRADE = 100


class Student:
    """Студент: id незмінний, оцінки доступні лише як кортеж.

    Оцінки (0..100) додаються тільки методом add_grade.
    """

    def __init__(self, student_id, name, grades=None):
        """Створити студента; id — додатне ціле число."""
        self._id = require_positive(require_int(student_id, "id"), "id")
        self.name = name
        self._grades = []
        for grade in grades or []:
            self.add_grade(grade)

    @property
    def id(self):
        """Ідентифікатор студента (лише читання)."""
        return self._id

    @property
    def name(self):
        """Ім'я: непорожнє, пробіли по краях відкидаються."""
        return self._name

    @name.setter
    def name(self, value):
        self._name = require_text(value, "name").strip()

    @property
    def grades(self):
        """Оцінки як кортеж (змінити ззовні не можна)."""
        return tuple(self._grades)

    def add_grade(self, grade):
        """Додати оцінку з діапазону 0..100."""
        require_number(grade, "grade")
        bounds = (MIN_GRADE, MAX_GRADE)
        self._grades.append(require_in_range(grade, bounds, "grade"))


if __name__ == "__main__":
    a = Student(1, " Іваненко ", [90, 75])
    b = Student(2, "Петренко")
    a.add_grade(100)
    print(a.id, a.name, a.grades)  # 1 Іваненко (90, 75, 100)
    print(b.id, b.name, b.grades)  # 2 Петренко ()
