"""Задача 9.10: шари Repository → UserService, пакетна обробка."""


class ServiceError(Exception):
    """Базова помилка сервісних шарів."""


class NotFoundError(ServiceError):
    """Сутність не знайдено; entity_id — шуканий ідентифікатор."""

    def __init__(self, entity_id):
        super().__init__(f"не знайдено: {entity_id!r}")
        self.entity_id = entity_id


class UserNotFoundError(ServiceError):
    """Користувача не знайдено; user_id — його ідентифікатор."""

    def __init__(self, user_id):
        super().__init__(f"користувача {user_id!r} не знайдено")
        self.user_id = user_id


class BatchError(ServiceError):
    """Частина елементів не оброблено.

    errors — виняток для кожного невдалого елемента,
    items — самі елементи (у тому ж порядку).
    """

    def __init__(self, errors, items):
        super().__init__(f"помилок у пакеті: {len(errors)}")
        self.errors = list(errors)
        self.items = list(items)


class Repository:
    """Сховище записів за ідентифікатором (нижній шар)."""

    def __init__(self, records=None):
        """Створити сховище з копією словника records."""
        self._records = dict(records or {})

    def get(self, entity_id):
        """Запис за id або NotFoundError."""
        if entity_id not in self._records:
            raise NotFoundError(entity_id)
        return self._records[entity_id]


class UserService:
    """Сервіс користувачів (верхній шар)."""

    def __init__(self, repository):
        """Прийняти сховище користувачів."""
        self._repository = repository

    def get_user(self, user_id):
        """Користувач за id; NotFoundError → UserNotFoundError."""
        try:
            return self._repository.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error


def process_all(items, fn):
    """Обробити всі елементи; у кінці BatchError, якщо були помилки."""
    results, errors, failed = [], [], []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append(error)
            failed.append(item)
    if errors:
        raise BatchError(errors, failed)
    return results
