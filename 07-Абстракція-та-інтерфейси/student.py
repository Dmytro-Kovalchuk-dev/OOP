"""Задача 7.6 (частина 1): сутність Student."""
from validators import require_int, require_positive, require_text


class Student:
    """Студент з ідентифікатором (додатне ціле) та ім'ям."""

    def __init__(self, student_id, name):
        """Створити студента."""
        self.id = require_positive(require_int(student_id, "id"), "id")
        self.name = require_text(name, "name").strip()

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Student({self.id!r}, {self.name!r})"
