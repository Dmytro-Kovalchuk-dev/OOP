"""Задача 8.2: Computer складається з CPU, RAM, Disk (композиція)."""
from validators import require_non_negative, require_text

PART_FIELDS = 3


class Part:
    """Незмінна комплектуюча: назва, характеристика, ціна."""

    KIND = "Деталь"

    def __init__(self, name, characteristic, price):
        """Створити деталь; ціна не може бути від'ємною."""
        self._name = require_text(name, "name")
        self._characteristic = require_text(characteristic, "characteristic")
        self._price = require_non_negative(price, "price")

    @property
    def name(self):
        """Назва."""
        return self._name

    @property
    def price(self):
        """Ціна."""
        return self._price

    def describe(self):
        """Рядок «ТИП: назва (характеристика) — ціна»."""
        return (f"{self.KIND}: {self._name} ({self._characteristic})"
                f" — {self._price:.2f}")


class CPU(Part):
    """Процесор."""

    KIND = "CPU"


class RAM(Part):
    """Оперативна пам'ять."""

    KIND = "RAM"


class Disk(Part):
    """Накопичувач."""

    KIND = "Disk"


def _build(part_class, fields):
    """Створити деталь за кортежем (назва, характеристика, ціна)."""
    if not isinstance(fields, (tuple, list)) or len(fields) != PART_FIELDS:
        raise TypeError("опис деталі: (назва, характеристика, ціна)")
    return part_class(*fields)


class Computer:
    """Комп'ютер із процесором, пам'яттю та диском.

    Зв'язок: композиція. Деталі створює сам Computer за описами,
    а назовні віддаються лише незмінні об'єкти.
    """

    def __init__(self, cpu, ram, disk):
        """Створити комп'ютер; кожен аргумент — (назва, хар., ціна)."""
        self._parts = (_build(CPU, cpu), _build(RAM, ram),
                       _build(Disk, disk))

    @property
    def parts(self):
        """Кортеж деталей (лише для читання)."""
        return self._parts

    def total_price(self):
        """Сумарна ціна всіх деталей."""
        return sum(part.price for part in self._parts)

    def spec(self):
        """Текстова специфікація з підсумковою ціною."""
        lines = [part.describe() for part in self._parts]
        lines.append(f"Разом: {self.total_price():.2f}")
        return "\n".join(lines)
