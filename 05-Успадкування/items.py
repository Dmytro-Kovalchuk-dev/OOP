"""Задача 5.10 (частина 1): предмети гри."""
from validators import require_positive, require_text


class Item:
    """Предмет із назвою та вагою (кг)."""

    def __init__(self, name, weight):
        """Створити предмет; вага додатна."""
        self.name = require_text(name, "name").strip()
        self.weight = require_positive(weight, "weight")

    def describe(self):
        """Назва та вага."""
        return f"{self.name} ({self.weight} кг)"


class Weapon(Item):
    """Зброя: предмет зі шкодою."""

    def __init__(self, name, weight, damage):
        """Створити зброю; шкода додатна."""
        super().__init__(name, weight)
        self.damage = require_positive(damage, "damage")

    def describe(self):
        """Базовий опис плюс шкода."""
        return f"{super().describe()}, шкода {self.damage}"


class Potion(Item):
    """Зілля: предмет, що лікує."""

    def __init__(self, name, weight, healing):
        """Створити зілля; лікування додатне."""
        super().__init__(name, weight)
        self.healing = require_positive(healing, "healing")

    def describe(self):
        """Базовий опис плюс лікування."""
        return f"{super().describe()}, лікує {self.healing}"


class Armor(Item):
    """Броня: предмет із захистом."""

    def __init__(self, name, weight, defense):
        """Створити броню; захист додатний."""
        super().__init__(name, weight)
        self.defense = require_positive(defense, "defense")

    def describe(self):
        """Базовий опис плюс захист."""
        return f"{super().describe()}, захист {self.defense}"
