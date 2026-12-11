"""Задача 2.9: піца з добавками."""
from validators import require_int, require_text

BASE_PRICES = {25: 120, 30: 150, 35: 180, 40: 210}
DEFAULT_SIZE = 30
TOPPING_PRICE = 10


class Pizza:
    """Піца заданого розміру (25, 30, 35 або 40 см) з добавками."""

    def __init__(self, size=DEFAULT_SIZE, toppings=None):
        """Створити піцю; toppings копіюється, а не зберігається як є."""
        if require_int(size, "size") not in BASE_PRICES:
            raise ValueError(f"size має бути одним із {list(BASE_PRICES)}")
        self.size = size
        self.toppings = []
        for topping in toppings or []:
            self.add(topping)

    def add(self, topping):
        """Додати добавку й повернути self для ланцюжка викликів."""
        self.toppings.append(require_text(topping, "topping"))
        return self

    def price(self):
        """Базова ціна за розмір + 10 за кожну добавку."""
        return BASE_PRICES[self.size] + TOPPING_PRICE * len(self.toppings)


if __name__ == "__main__":
    a = Pizza().add("сир").add("гриби")
    b = Pizza(40, ["шинка"])
    c = Pizza(25)
    print(a.toppings, b.toppings, c.toppings)  # списки окремі
    print(a.price(), b.price(), c.price())  # 170 220 120
