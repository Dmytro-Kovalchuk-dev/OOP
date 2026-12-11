"""Задача 1.5: студент."""
from validators import require_number, require_text

MIN_GRADE = 0
MAX_GRADE = 100
PASSING_GRADE = 60


class Student:
    """Студент із прізвищем і списком оцінок (0..100).

    Борг є, якщо хоча б одна оцінка нижча за прохідний бал 60.
    """

    def __init__(self, last_name, grades=None):
        self.last_name = require_text(last_name, "last_name")
        self.grades = []
        for grade in grades or []:
            self.add_grade(grade)

    def add_grade(self, g):
        """Додати оцінку з діапазону 0..100."""
        require_number(g, "g")
        if not MIN_GRADE <= g <= MAX_GRADE:
            raise ValueError(f"g має бути в межах {MIN_GRADE}..{MAX_GRADE}")
        self.grades.append(g)

    def average(self):
        """Середня оцінка; без оцінок — ValueError."""
        return sum(self._require_grades()) / len(self.grades)

    def best(self):
        """Найвища оцінка; без оцінок — ValueError."""
        return max(self._require_grades())

    def has_debt(self):
        """Чи є оцінка нижча за 60."""
        return any(g < PASSING_GRADE for g in self.grades)

    def _require_grades(self):
        if not self.grades:
            raise ValueError("у студента ще немає оцінок")
        return self.grades


if __name__ == "__main__":
    a = Student("Іваненко", [90, 75])
    b = Student("Петренко", [50, 100])
    c = Student("Сидоренко")
    a.add_grade(60)
    print(a.average(), a.best(), a.has_debt())  # 75.0 90 False
    print(b.average(), b.best(), b.has_debt())  # 75.0 100 True
    print(c.grades, c.has_debt())  # [] False
