"""Задача 5.6: люди, студенти й викладачі."""
from validators import require_in_range, require_int, require_text

AGE_RANGE = (0, 150)


class Person:
    """Людина з прізвищем і віком (0..150)."""

    def __init__(self, last_name, age):
        """Створити людину; вік — ціле число 0..150."""
        self.last_name = require_text(last_name, "last_name").strip()
        self.age = require_in_range(require_int(age, "age"), AGE_RANGE, "age")

    def info(self):
        """Прізвище та вік."""
        return f"{self.last_name}, {self.age} р."


class Student(Person):
    """Студент: людина з групою."""

    def __init__(self, last_name, age, group):
        """Створити студента з непорожньою групою."""
        super().__init__(last_name, age)
        self.group = require_text(group, "group").strip()

    def info(self):
        """Базова інформація плюс група."""
        return f"{super().info()}, група {self.group}"


class Teacher(Person):
    """Викладач: людина з кафедрою."""

    def __init__(self, last_name, age, department):
        """Створити викладача з непорожньою кафедрою."""
        super().__init__(last_name, age)
        self.department = require_text(department, "department").strip()

    def info(self):
        """Базова інформація плюс кафедра."""
        return f"{super().info()}, кафедра {self.department}"


def students_only(people):
    """Усі студенти зі списку (isinstance), у вихідному порядку."""
    return [person for person in people if isinstance(person, Student)]


if __name__ == "__main__":
    crowd = [Person("Шевченко", 40), Student("Коваль", 19, "КН-21"),
             Teacher("Мельник", 50, "ПЗ"), Student("Бондар", 20, "КН-22")]
    for member in crowd:
        print(member.info())
    print([s.last_name for s in students_only(crowd)])  # ['Коваль', 'Бондар']
