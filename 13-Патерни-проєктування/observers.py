"""Задача 13.7 (частина 2): конкретні спостерігачі."""
from stock import Observer
from validators import require_positive


class PriceLogger(Observer):
    """Пише історію цін."""

    def __init__(self):
        """Створити порожню історію."""
        self._history = []

    @property
    def history(self):
        """Історія пар (символ, ціна) — кортеж."""
        return tuple(self._history)

    def update(self, symbol, price):
        """Записати нову ціну."""
        self._history.append((symbol, price))


class AlertObserver(Observer):
    """Повідомляє, коли ціна перевищує поріг."""

    def __init__(self, threshold):
        """Задати поріг > 0."""
        self._threshold = require_positive(threshold, "threshold")
        self._alerts = []

    @property
    def alerts(self):
        """Повідомлення про перевищення (кортеж)."""
        return tuple(self._alerts)

    def update(self, symbol, price):
        """Додати попередження, якщо price > threshold."""
        if price > self._threshold:
            self._alerts.append(
                f"{symbol}: {price} > {self._threshold}")
