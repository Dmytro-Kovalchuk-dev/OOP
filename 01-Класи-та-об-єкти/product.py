"""Задача 1.8: товар зі знижкою."""
from validators import require_int, require_non_negative, require_text

MAX_DISCOUNT = 100
PERCENT = 100


class Product:
    """Товар з назвою, ціною та знижкою у відсотках (0..100)."""

    def __init__(self, name, price, discount=0):
        self.name = require_text(name, "name")
        self.price = require_non_negative(price, "price")
        self.discount = 0
        self.set_discount(discount)

    def set_discount(self, p):
        """Встановити знижку у відсотках (0..100)."""
        if not 0 <= require_non_negative(p, "p") <= MAX_DISCOUNT:
            raise ValueError(f"p має бути в межах 0..{MAX_DISCOUNT}")
        self.discount = p

    def final_price(self):
        """Ціна за одиницю з урахуванням знижки."""
        return self.price * (PERCENT - self.discount) / PERCENT

    def total(self, qty):
        """Вартість qty одиниць товару зі знижкою."""
        if require_int(qty, "qty") < 0:
            raise ValueError("qty не може бути від'ємним")
        return self.final_price() * qty


if __name__ == "__main__":
    a = Product("Ноутбук", 20000, 10)
    b = Product("Мишка", 500)
    c = Product("Кабель", 100, 50)
    print(a.final_price(), b.final_price(), c.final_price())
    # 18000.0 500.0 50.0
    b.set_discount(20)
    print(b.final_price(), b.total(3), a.discount)  # 400.0 1200.0 10
