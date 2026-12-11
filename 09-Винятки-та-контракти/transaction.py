"""Задача 9.5: Database і менеджер контексту Transaction."""
import copy


class Database:
    """Проста база даних: словник data."""

    def __init__(self, data=None):
        """Створити базу з копією початкових даних."""
        self.data = dict(data or {})


class Transaction:
    """Менеджер контексту: при винятку відкочує зміни db.data.

    Виняток не гаситься — після відкату він летить далі.
    """

    def __init__(self, db):
        """Прив'язати транзакцію до бази db."""
        if not isinstance(db, Database):
            raise TypeError("db має бути Database")
        self._db = db
        self._snapshot = None

    def __enter__(self):
        self._snapshot = copy.deepcopy(self._db.data)
        return self._db

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            self._db.data.clear()
            self._db.data.update(self._snapshot)
        self._snapshot = None
        return False
