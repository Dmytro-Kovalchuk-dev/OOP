"""Задача 5.7: множинне успадкування та MRO."""
from validators import require_text


class Mover:
    """Кінець ланцюжка super(): жодних способів пересування."""

    def __init__(self, name):
        """Створити істоту з непорожнім ім'ям."""
        self.name = require_text(name, "name").strip()

    def move(self):
        """Порожній список: далі по ланцюжку нічого додавати."""
        return []


class Flyer(Mover):
    """Вміє літати."""

    def move(self):
        """«літає» плюс способи з наступних класів MRO."""
        return ["літає"] + super().move()


class Swimmer(Mover):
    """Вміє плавати."""

    def move(self):
        """«плаває» плюс способи з наступних класів MRO."""
        return ["плаває"] + super().move()


class Walker(Mover):
    """Вміє ходити."""

    def move(self):
        """«ходить» плюс способи з наступних класів MRO."""
        return ["ходить"] + super().move()


class Duck(Flyer, Swimmer, Walker):
    """Качка: літає, плаває й ходить (порядок задає MRO)."""

    def __init__(self, name):
        """Створити качку; ім'я обробляє Mover через ланцюжок MRO."""
        super().__init__(name)

    def describe(self):
        """Речення про те, як качка пересувається."""
        return f"{self.name}: {', '.join(self.move())}"


def mro_names(cls):
    """Імена класів у порядку розв'язання методів (MRO)."""
    return [klass.__name__ for klass in cls.mro()]


if __name__ == "__main__":
    duck = Duck("Дональд")
    print(duck.describe())  # Дональд: літає, плаває, ходить
    print(mro_names(Duck))  # ['Duck', 'Flyer', 'Swimmer', 'Walker', ...]
    print(Flyer("Орел").move(), Swimmer("Щука").move())  # ['літає'] ['плаває']
