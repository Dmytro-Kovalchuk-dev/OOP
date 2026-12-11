"""Задача 2.7: грошова сума в копійках."""
import re
from decimal import ROUND_HALF_UP, Decimal

from validators import require_int, require_non_negative, require_text

KOPECKS_PER_UAH = 100
AMOUNT_PATTERN = re.compile(r"\d+(\.\d{1,2})?")


def _to_kopecks(amount):
    """Перевести гривні (Decimal) у ціле число копійок з округленням."""
    exact = amount * KOPECKS_PER_UAH
    return int(exact.quantize(Decimal(1), rounding=ROUND_HALF_UP))


class Money:
    """Сума в гривнях, що зберігається як ціле число копійок (>= 0)."""

    def __init__(self, kopecks=0):
        """Створити суму з кількості копійок."""
        self.kopecks = require_non_negative(require_int(kopecks, "kopecks"),
                                            "kopecks")

    @classmethod
    def from_float(cls, x):
        """Створити суму з дробового числа гривень (округлення half-up)."""
        require_non_negative(x, "x")
        return cls(_to_kopecks(Decimal(str(x))))

    @classmethod
    def from_string(cls, text):
        """Створити суму з рядка на кшталт "12.50" (до 2 знаків)."""
        cleaned = require_text(text, "text").strip()
        if AMOUNT_PATTERN.fullmatch(cleaned) is None:
            raise ValueError("очікується сума на кшталт 12.50")
        return cls(_to_kopecks(Decimal(cleaned)))

    def to_float(self):
        """Сума в гривнях як дробове число."""
        return self.kopecks / KOPECKS_PER_UAH

    def __str__(self):
        """Сума у форматі 12.50 грн."""
        uah, kop = divmod(self.kopecks, KOPECKS_PER_UAH)
        return f"{uah}.{kop:02d} грн"


if __name__ == "__main__":
    a = Money(1250)
    b = Money.from_float(0.1 + 0.2)
    c = Money.from_string("99.9")
    print(a, "|", b, "|", c)  # 12.50 грн | 0.30 грн | 99.90 грн
    print(a.to_float(), b.kopecks, c.kopecks)  # 12.5 30 9990
