"""Задача 12.9 (частина 2): інтерфейс RateProvider і реалізації."""
from abc import ABC, abstractmethod


class RateProvider(ABC):
    """Protected Variations: стабільний інтерфейс навколо точки варіації
    (будь-яке джерело курсів валют)."""

    @abstractmethod
    def rate(self, source, target):
        """Скільки одиниць target дають за одну одиницю source."""


class FixedRates(RateProvider):
    """Фіксована таблиця курсів {(source, target): курс}."""

    def __init__(self, table):
        """Скопіювати таблицю курсів."""
        self._table = dict(table)

    def rate(self, source, target):
        """Курс; для однакових валют 1; невідомий — KeyError."""
        if source == target:
            return 1
        return self._table[(source, target)]


class CachedRates(RateProvider):
    """Обгортка: кешує відповіді й рахує звернення до джерела."""

    def __init__(self, source):
        """Обернути інше джерело курсів."""
        if not isinstance(source, RateProvider):
            raise TypeError("source має бути RateProvider")
        self._source = source
        self._cache = {}
        self._calls = 0

    @property
    def source_calls(self):
        """Скільки разів довелося звернутися до джерела."""
        return self._calls

    def rate(self, source, target):
        """Курс із кешу або з джерела (з підрахунком звернень)."""
        key = (source, target)
        if key not in self._cache:
            self._cache[key] = self._source.rate(source, target)
            self._calls += 1
        return self._cache[key]
