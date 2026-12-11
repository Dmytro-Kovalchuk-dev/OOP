"""Задача 13.9 (частина 1): стани замовлення (патерн State)."""


class InvalidTransition(Exception):
    """Недопустимий перехід: state — поточний стан, action — дія."""

    def __init__(self, state, action):
        super().__init__(f"зі стану {state!r} не можна виконати {action!r}")
        self.state = state
        self.action = action


class State:
    """Базовий стан: усі дії за замовчуванням заборонені."""

    NAME = "state"

    def _deny(self, action):
        raise InvalidTransition(self.NAME, action)

    def pay(self):
        """Оплатити; повертає наступний стан."""
        self._deny("pay")

    def ship(self):
        """Відправити; повертає наступний стан."""
        self._deny("ship")

    def deliver(self):
        """Доставити; повертає наступний стан."""
        self._deny("deliver")

    def cancel(self):
        """Скасувати; повертає наступний стан."""
        self._deny("cancel")


class New(State):
    """Нове: можна оплатити або скасувати."""

    NAME = "new"

    def pay(self):
        return Paid()

    def cancel(self):
        return Cancelled()


class Paid(State):
    """Оплачене: можна відправити або скасувати."""

    NAME = "paid"

    def ship(self):
        return Shipped()

    def cancel(self):
        return Cancelled()


class Shipped(State):
    """Відправлене: можна лише доставити."""

    NAME = "shipped"

    def deliver(self):
        return Delivered()


class Delivered(State):
    """Доставлене (кінцевий стан)."""

    NAME = "delivered"


class Cancelled(State):
    """Скасоване (кінцевий стан)."""

    NAME = "cancelled"
