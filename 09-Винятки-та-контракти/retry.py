"""Задача 9.4: retry із накопиченням помилок."""
from validators import require_int


class RetryError(Exception):
    """Усі спроби невдалі; errors — список винятків, attempts — їх число."""

    def __init__(self, errors):
        super().__init__(f"усі {len(errors)} спроб(и) невдалі")
        self.errors = list(errors)
        self.attempts = len(errors)


def _as_tuple(exceptions):
    """Нормалізувати exceptions до кортежу класів винятків."""
    items = exceptions if isinstance(exceptions, tuple) else (exceptions,)
    for item in items:
        if not (isinstance(item, type) and issubclass(item, Exception)):
            raise TypeError("exceptions: клас або кортеж класів винятків")
    return items


def retry(fn, attempts, exceptions):
    """Викликати fn() до першого успіху, не більше attempts разів.

    Ловить лише exceptions; інші винятки пролітають одразу.
    Після останньої невдачі кидає RetryError (cause — остання помилка).
    """
    if require_int(attempts, "attempts") < 1:
        raise ValueError("attempts має бути не менше 1")
    caught = _as_tuple(exceptions)
    errors = []
    for _ in range(attempts):
        try:
            return fn()
        except caught as error:
            errors.append(error)
    raise RetryError(errors) from errors[-1]
