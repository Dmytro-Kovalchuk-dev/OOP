"""Задача 7.6 (частина 2): інтерфейс репозиторію та реалізація в пам'яті."""
from abc import ABC, abstractmethod

from student import Student


class Repository(ABC):
    """Інтерфейс репозиторію сутностей з унікальним id."""

    @abstractmethod
    def add(self, entity):
        """Додати сутність; дублікат id — ValueError."""

    @abstractmethod
    def get(self, entity_id):
        """Сутність за id; немає — KeyError."""

    @abstractmethod
    def all(self):
        """Список усіх сутностей у порядку додавання."""

    @abstractmethod
    def remove(self, entity_id):
        """Видалити сутність за id й повернути її; немає — KeyError."""


class InMemoryRepository(Repository):
    """Репозиторій студентів у пам'яті."""

    def __init__(self):
        """Створити порожній репозиторій."""
        self._items = {}

    def add(self, entity):
        """Додати студента; не Student — TypeError, дублікат — ValueError."""
        if not isinstance(entity, Student):
            raise TypeError("entity має бути студентом (Student)")
        if entity.id in self._items:
            raise ValueError(f"студент з id {entity.id} уже існує")
        self._items[entity.id] = entity

    def get(self, entity_id):
        """Студент за id (KeyError, якщо немає)."""
        return self._items[entity_id]

    def all(self):
        """Копія списку студентів у порядку додавання."""
        return list(self._items.values())

    def remove(self, entity_id):
        """Видалити й повернути студента (KeyError, якщо немає)."""
        return self._items.pop(entity_id)


if __name__ == "__main__":
    repo = InMemoryRepository()
    repo.add(Student(1, "Іваненко"))
    repo.add(Student(2, "Петренко"))
    try:
        repo.add(Student(1, "Дублікат"))
    except ValueError as error:
        print("Помилка:", error)  # Помилка: студент з id 1 уже існує
    print(repo.get(2), repo.remove(1), repo.all())
