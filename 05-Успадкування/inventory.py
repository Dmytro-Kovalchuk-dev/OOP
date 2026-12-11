"""Задача 5.10 (частина 2): інвентар гравця."""
from items import Item, Weapon


class Inventory:
    """Інвентар: список предметів із пошуком за типом."""

    def __init__(self):
        """Створити порожній інвентар."""
        self._items = []

    def add(self, item):
        """Додати предмет (Item або нащадок), інакше TypeError."""
        if not isinstance(item, Item):
            raise TypeError("item має бути предметом (Item)")
        self._items.append(item)

    def total_weight(self):
        """Сумарна вага всіх предметів (порожній — 0)."""
        return sum(item.weight for item in self._items)

    def of_type(self, cls):
        """Предмети заданого класу (і його нащадків) через isinstance."""
        if not isinstance(cls, type):
            raise TypeError("cls має бути класом")
        return [item for item in self._items if isinstance(item, cls)]

    def strongest_weapon(self):
        """Зброя з найбільшою шкодою (перша з рівних) або None."""
        return max(self.of_type(Weapon), key=lambda w: w.damage, default=None)


if __name__ == "__main__":
    bag = Inventory()
    sword, axe = Weapon("Меч", 3, 12), Weapon("Сокира", 5, 15)
    for thing in (sword, axe):
        bag.add(thing)
    print(bag.total_weight(), bag.strongest_weapon().name)  # 8 Сокира
    print(len(bag.of_type(Item)), len(bag.of_type(Weapon)))  # 2 2
