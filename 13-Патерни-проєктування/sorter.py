"""Задача 13.6 (частина 3): Sorter (контекст патерну Strategy)."""
from sort_strategies import SortStrategy


class Sorter:
    """Context: сортує за поточною стратегією, яку можна змінити."""

    def __init__(self, strategy):
        """Прийняти стратегію."""
        self.set_strategy(strategy)

    def set_strategy(self, strategy):
        """Замінити стратегію під час виконання."""
        if not isinstance(strategy, SortStrategy):
            raise TypeError("strategy має бути SortStrategy")
        self._strategy = strategy

    def sort(self, items):
        """Новий відсортований список; вихідний не змінюється."""
        return self._strategy.sort(list(items))
