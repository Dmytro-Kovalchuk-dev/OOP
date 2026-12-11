"""Задача 10.3: Cart зі списком позицій (default_factory)."""
from dataclasses import dataclass, field

from validators import (require_int, require_non_negative,
                        require_text)


@dataclass(frozen=True)
class CartItem:
    """Позиція кошика: назва, ціна за одиницю, кількість."""

    name: str
    price: float
    qty: int

    def __post_init__(self):
        require_text(self.name, "name")
        require_non_negative(self.price, "price")
        if require_int(self.qty, "qty") <= 0:
            raise ValueError("qty має бути додатним")

    def cost(self):
        """Вартість позиції."""
        return self.price * self.qty


@dataclass
class Cart:
    """Кошик. Кожен кошик отримує власний список (default_factory)."""

    items: list = field(default_factory=list)

    def add(self, name, price, qty=1):
        """Додати позицію."""
        self.items.append(CartItem(name, price, qty))

    def total(self):
        """Загальна вартість кошика."""
        return sum(item.cost() for item in self.items)
