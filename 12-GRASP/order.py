"""Задача 12.1 — GRASP: Information Expert (розрахунки без «калькулятора»)."""
from validators import require_int, require_non_negative, require_text

PERCENT = 100


class Product:
    """Товар. Information Expert: ціну знає лише він, тому сам
    рахує вартість заданої кількості (геттера ціни немає)."""

    def __init__(self, name, price):
        """Створити товар із ціною >= 0."""
        self._name = require_text(name, "name")
        self._price = require_non_negative(price, "price")

    def cost_of(self, qty):
        """Вартість qty одиниць цього товару."""
        return self._price * qty

    def __repr__(self):
        return f"Product({self._name!r})"


class OrderLine:
    """Рядок замовлення. Information Expert: тримає товар і кількість,
    отже саме він знає свій підсумок subtotal()."""

    def __init__(self, product, qty):
        """Створити рядок; qty — додатне ціле."""
        if not isinstance(product, Product):
            raise TypeError("product має бути Product")
        if require_int(qty, "qty") <= 0:
            raise ValueError("qty має бути додатним")
        self._product = product
        self._qty = qty

    def subtotal(self):
        """Вартість рядка без знижки."""
        return self._product.cost_of(self._qty)


class Order:
    """Замовлення. Information Expert: має рядки та знижку, тому саме
    воно рахує total(); Creator: створює свої рядки в add()."""

    def __init__(self, discount_pct=0):
        """Створити замовлення зі знижкою 0..100 відсотків."""
        require_non_negative(discount_pct, "discount_pct")
        if discount_pct > PERCENT:
            raise ValueError("discount_pct не може перевищувати 100")
        self._discount = discount_pct
        self._lines = []

    def add(self, product, qty):
        """Додати рядок «товар × кількість»."""
        self._lines.append(OrderLine(product, qty))

    def total(self):
        """Підсумок замовлення зі знижкою (до копійок)."""
        gross = sum(line.subtotal() for line in self._lines)
        return round(gross * (PERCENT - self._discount) / PERCENT, 2)
