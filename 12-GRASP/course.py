"""Задача 12.2 — GRASP: Creator (Course створює Enrollment)."""
from validators import require_int, require_text


class Enrollment:
    """Запис студента на курс (створюється лише курсом)."""

    def __init__(self, student):
        """Запам'ятати студента."""
        self._student = require_text(student, "student")

    @property
    def student(self):
        """Ім'я студента."""
        return self._student


class Course:
    """Курс. Creator: містить записи й має все для їх створення
    (студент, місця), тому сам створює Enrollment у enroll()."""

    def __init__(self, title, capacity):
        """Створити курс із місткістю capacity > 0."""
        self._title = require_text(title, "title")
        if require_int(capacity, "capacity") <= 0:
            raise ValueError("capacity має бути додатним")
        self._capacity = capacity
        self._enrollments = []

    def enroll(self, student):
        """Записати студента; дублікат або переповнення — ValueError."""
        if student in self.students():
            raise ValueError(f"{student} уже записаний")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("на курсі немає вільних місць")
        enrollment = Enrollment(student)
        self._enrollments.append(enrollment)
        return enrollment

    def students(self):
        """Студенти курсу (кортеж, лише для читання)."""
        return tuple(e.student for e in self._enrollments)
