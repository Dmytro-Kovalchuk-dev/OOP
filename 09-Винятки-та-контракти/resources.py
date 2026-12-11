"""Задача 9.6: Resource (клас) і opened() (@contextmanager)."""
from contextlib import contextmanager

from validators import require_text


class Resource:
    """Ресурс; у журнал log пише «open імʼя» та «close імʼя»."""

    def __init__(self, name, log):
        """Створити закритий ресурс; log — список для записів."""
        self._name = require_text(name, "name")
        self._log = log
        self._open = False

    @property
    def is_open(self):
        """True, якщо ресурс відкрито."""
        return self._open

    def __enter__(self):
        self._open = True
        self._log.append(f"open {self._name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self._open = False
        self._log.append(f"close {self._name}")
        return False


@contextmanager
def opened(name, log):
    """Те саме, що Resource, але через генератор; віддає імʼя."""
    log.append(f"open {require_text(name, 'name')}")
    try:
        yield name
    finally:
        log.append(f"close {name}")
