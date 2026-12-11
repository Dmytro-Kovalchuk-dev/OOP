"""Задача 3.7: склад із прихованим словником товарів."""
from validators import require_int, require_positive, require_text


def _require_quantity(qty):
    """Повернути qty, якщо це додатне ціле число."""
    return require_positive(require_int(qty, "qty"), "qty")


class Inventory:
    """Склад: внутрішній словник «товар → кількість» недоступний ззовні.

    Товари з нульовою кількістю зі складу прибираються.
    """

    def __init__(self):
        """Створити порожній склад."""
        self._items = {}

    def add(self, name, qty):
        """Додати qty одиниць товару name."""
        amount = _require_quantity(qty)
        self._items[require_text(name, "name")] = self.quantity(name) + amount

    def remove(self, name, qty):
        """Забрати qty одиниць; більше, ніж є, — ValueError."""
        amount = _require_quantity(qty)
        have = self.quantity(require_text(name, "name"))
        if amount > have:
            raise ValueError(f"на складі лише {have} од. товару {name!r}")
        if amount == have:
            del self._items[name]
        else:
            self._items[name] = have - amount

    def quantity(self, name):
        """Кількість товару (0, якщо його немає)."""
        return self._items.get(name, 0)

    def items(self):
        """Копія словника «товар → кількість»."""
        return dict(self._items)


if __name__ == "__main__":
    a, b = Inventory(), Inventory()
    a.add("яблука", 10)
    a.add("яблука", 5)
    a.add("груші", 3)
    a.remove("груші", 3)
    a.items()["яблука"] = 0  # змінюється лише копія
    print(a.items(), b.items())  # {'яблука': 15} {}
    print(a.quantity("яблука"), a.quantity("груші"))  # 15 0
