"""Задача 13.9 (частина 2): Order — контекст патерну State."""
from states import New


class Order:
    """Context: делегує дії поточному об'єкту-стану."""

    def __init__(self, state=None):
        """Створити замовлення (за замовчуванням у стані New)."""
        self._state = state if state is not None else New()

    @property
    def state(self):
        """Назва поточного стану."""
        return self._state.NAME

    def pay(self):
        """Оплатити."""
        self._state = self._state.pay()

    def ship(self):
        """Відправити."""
        self._state = self._state.ship()

    def deliver(self):
        """Доставити."""
        self._state = self._state.deliver()

    def cancel(self):
        """Скасувати."""
        self._state = self._state.cancel()
