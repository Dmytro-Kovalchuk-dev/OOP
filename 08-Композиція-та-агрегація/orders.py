"""Задача 8.5: Order володіє рядками OrderLine (композиція)."""
from validators import require_int, require_non_negative, require_text


class Product:
    """Незмінний товар: назва й ціна; рівність — за обома полями."""

    def __init__(self, name, price):
        """Створити товар із ціною price >= 0."""
        self._name = require_text(name, "name")
        self._price = require_non_negative(price, "price")

    @property
    def name(self):
        """Назва."""
        return self._name

    @property
    def price(self):
        """Ціна за одиницю."""
        return self._price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return (self._name, self._price) == (other._name, other._price)

    def __hash__(self):
        return hash((self._name, self._price))


class OrderLine:
    """Незмінний рядок замовлення: товар і кількість."""

    def __init__(self, product, qty):
        """Створити рядок; qty — додатне ціле."""
        if not isinstance(product, Product):
            raise TypeError("product має бути Product")
        if require_int(qty, "qty") <= 0:
            raise ValueError("qty має бути додатним")
        self._product = product
        self._qty = qty

    @property
    def product(self):
        """Товар."""
        return self._product

    @property
    def qty(self):
        """Кількість."""
        return self._qty

    def total(self):
        """Вартість рядка."""
        return self._product.price * self._qty


class Order:
    """Замовлення з рядками.

    Зв'язок: композиція. Рядки створює сам Order, а назовні віддає
    лише кортеж незмінних об'єктів, тож стан змінити не вдасться.
    """

    def __init__(self):
        """Створити порожнє замовлення."""
        self._lines = []

    def add(self, product, qty):
        """Додати товар; однакові товари об'єднуються в один рядок."""
        new_line = OrderLine(product, qty)
        for index, line in enumerate(self._lines):
            if line.product == product:
                merged = line.qty + new_line.qty
                self._lines[index] = OrderLine(product, merged)
                return
        self._lines.append(new_line)

    def lines(self):
        """Рядки замовлення (кортеж, лише для читання)."""
        return tuple(self._lines)

    def total(self):
        """Загальна вартість замовлення."""
        return sum(line.total() for line in self._lines)
