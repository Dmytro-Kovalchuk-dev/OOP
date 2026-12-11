"""Задача 7.2: шаблонний метод — звіти."""
from abc import ABC, abstractmethod

from validators import (
    require_int, require_non_negative, require_number, require_text,
)

DEFAULT_FOOTER = "--- кінець звіту ---"


class Report(ABC):
    """Звіт: build() складає шапку, рядки й підвал.

    Шапку й рядки задає нащадок, підвал має значення за замовчуванням.
    """

    def build(self):
        """Готовий текст звіту (шаблонний метод)."""
        lines = [self._header(), *self._rows(), self._footer()]
        return "\n".join(lines)

    @abstractmethod
    def _header(self):
        """Шапка звіту."""

    @abstractmethod
    def _rows(self):
        """Список рядків звіту."""

    def _footer(self):
        """Підвал за замовчуванням; нащадок може перевизначити."""
        return DEFAULT_FOOTER


def _checked_mapping(data, check_value):
    """Копія словника: ключі — непорожні рядки, значення пройшли перевірку."""
    if not isinstance(data, dict):
        raise TypeError("очікується словник")
    return {require_text(k, "ключ"): check_value(v) for k, v in data.items()}


class SalesReport(Report):
    """Звіт про продажі: товар → сума; у підвалі — загальна сума."""

    def __init__(self, sales):
        """Створити звіт; суми — невід'ємні числа."""
        self._sales = _checked_mapping(
            sales, lambda v: require_non_negative(require_number(v, "сума"),
                                                  "сума"))

    def _header(self):
        """Шапка звіту про продажі."""
        return "ЗВІТ ПРО ПРОДАЖІ"

    def _rows(self):
        """Рядок «товар: сума» для кожного товару."""
        rows = self._sales.items()
        return [f"{item}: {amount:.2f}" for item, amount in rows]

    def _footer(self):
        """Підвал із загальною сумою."""
        return f"Разом: {sum(self._sales.values()):.2f}"


class InventoryReport(Report):
    """Звіт про залишки: товар → кількість; підвал за замовчуванням."""

    def __init__(self, stock):
        """Створити звіт; кількості — невід'ємні цілі числа."""
        self._stock = _checked_mapping(
            stock, lambda v: require_non_negative(require_int(v, "к-сть"),
                                                  "к-сть"))

    def _header(self):
        """Шапка звіту про залишки."""
        return "ЗВІТ ПРО ЗАЛИШКИ"

    def _rows(self):
        """Рядок «товар: N шт.» для кожного товару."""
        return [f"{item}: {qty} шт." for item, qty in self._stock.items()]


if __name__ == "__main__":
    sales = SalesReport({"Яблука": 100, "Груші": 50.5})
    stock = InventoryReport({"Болти": 10, "Гайки": 0})
    for report in (sales, stock):
        print(report.build(), end="\n\n")
