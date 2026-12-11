"""Задача 4.8: версія програмного забезпечення."""
import re
from functools import total_ordering

from validators import require_text

PATTERN = re.compile(r"\d+(\.\d+)*")


def _significant(components):
    """Компоненти без хвостових нулів (1.0 і 1.0.0 — це одне й те саме)."""
    parts = list(components)
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


@total_ordering
class Version:
    """Версія виду "1.2.10"; порівнюється за числовими компонентами.

    Тому 1.2.10 > 1.2.9, а 1.0 дорівнює 1.0.0. Список версій
    сортується через sorted().
    """

    def __init__(self, text):
        """Створити версію з рядка; некоректний формат — ValueError."""
        cleaned = require_text(text, "text").strip()
        if PATTERN.fullmatch(cleaned) is None:
            raise ValueError(f"некоректна версія: {text!r}")
        self._components = tuple(int(part) for part in cleaned.split("."))
        self._key = _significant(self._components)

    @property
    def components(self):
        """Числові компоненти версії (кортеж)."""
        return self._components

    def __eq__(self, other):
        """Рівність за значущими компонентами."""
        if not isinstance(other, Version):
            return NotImplemented
        return self._key == other._key

    def __lt__(self, other):
        """Менше за числовими компонентами."""
        if not isinstance(other, Version):
            return NotImplemented
        return self._key < other._key

    def __hash__(self):
        """Хеш узгоджений з рівністю."""
        return hash(self._key)

    def __str__(self):
        """Вигляд 1.2.10."""
        return ".".join(map(str, self._components))

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Version({str(self)!r})"


if __name__ == "__main__":
    a, b, c = Version("1.2.10"), Version("1.2.9"), Version("1.10")
    print(a > b, a < c, Version("1.0") == Version("1.0.0"))  # True True True
    print([str(v) for v in sorted([c, a, b])], repr(a))
