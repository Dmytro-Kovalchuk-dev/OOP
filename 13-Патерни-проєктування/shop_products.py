"""Задача 13.10 (частина 1): Product і ProductFactory (Factory)."""
from dataclasses import dataclass

from validators import require_non_negative, require_text

BOOK_VAT = 0.07
ELECTRONICS_VAT = 0.2


@dataclass(frozen=True)
class Product:
    """Незмінний товар: назва, ціна без ПДВ, ставка ПДВ."""

    name: str
    price: float
    vat_rate: float

    def __post_init__(self):
        require_text(self.name, "name")
        require_non_negative(self.price, "price")
        require_non_negative(self.vat_rate, "vat_rate")

    def gross(self):
        """Ціна з ПДВ (до копійок)."""
        return round(self.price * (1 + self.vat_rate), 2)


def _with_vat(rate):
    """Створити creator, що робить Product із заданою ставкою."""
    return lambda name, price: Product(name, price, rate)


class ProductFactory:
    """Factory: створює товари за видом; нові види — через register()."""

    def __init__(self):
        """Створити фабрику з видами book і electronics."""
        self._creators = {"book": _with_vat(BOOK_VAT),
                          "electronics": _with_vat(ELECTRONICS_VAT)}

    def register(self, kind, creator):
        """Додати вид; creator(name, price) → Product."""
        if kind in self._creators:
            raise ValueError(f"вид {kind!r} уже зареєстровано")
        self._creators[kind] = creator

    def create(self, kind, name, price):
        """Створити товар; невідомий вид — ValueError."""
        if kind not in self._creators:
            raise ValueError(f"невідомий вид товару: {kind!r}")
        return self._creators[kind](name, price)
