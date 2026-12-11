"""Задача 9.2: ValidationError, validate_user, collect_errors."""
MIN_AGE, MAX_AGE = 0, 150


class ValidationError(Exception):
    """Помилка перевірки: field — поле, message — опис проблеми."""

    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message


def _check_name(data):
    """Повернути помилку для імені або None."""
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return ValidationError("name", "відсутнє або порожнє")
    return None


def _check_age(data):
    """Повернути помилку для віку або None."""
    age = data.get("age")
    if isinstance(age, bool) or not isinstance(age, int):
        return ValidationError("age", "має бути цілим числом")
    if not MIN_AGE <= age <= MAX_AGE:
        return ValidationError(
            "age", f"має бути від {MIN_AGE} до {MAX_AGE}")
    return None


def _check_email(data):
    """Повернути помилку для email або None."""
    email = data.get("email")
    if not isinstance(email, str) or "@" not in email:
        return ValidationError("email", "має містити «@»")
    return None


CHECKS = (_check_name, _check_age, _check_email)


def collect_errors(data):
    """Список усіх помилок у data (порожній, якщо все гаразд)."""
    if not isinstance(data, dict):
        raise TypeError("data має бути словником")
    results = (check(data) for check in CHECKS)
    return [error for error in results if error is not None]


def validate_user(data):
    """Кинути ValidationError на першому проблемному полі."""
    errors = collect_errors(data)
    if errors:
        raise errors[0]
