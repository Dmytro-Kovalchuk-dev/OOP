"""Задача 12.7 — GRASP: Pure Fabrication (InvoiceRepository)."""
from validators import require_non_negative, require_text


class Invoice:
    """Рахунок: номер і сума. Про збереження нічого не знає."""

    def __init__(self, number, amount):
        """Створити рахунок із сумою >= 0."""
        self._number = require_text(number, "number")
        self._amount = require_non_negative(amount, "amount")

    @property
    def number(self):
        """Номер рахунку."""
        return self._number

    @property
    def amount(self):
        """Сума рахунку."""
        return self._amount


class InvoiceRepository:
    """Pure Fabrication: штучний клас, якого немає в предметній
    області. Він бере на себе збереження, щоб Invoice лишався
    зв'язним, а зберігання можна було замінити."""

    def __init__(self):
        """Створити порожнє сховище."""
        self._by_number = {}

    def save(self, invoice):
        """Зберегти; рахунок із тим самим номером замінюється."""
        if not isinstance(invoice, Invoice):
            raise TypeError("invoice має бути Invoice")
        self._by_number[invoice.number] = invoice

    def find(self, number):
        """Рахунок за номером або None."""
        return self._by_number.get(number)

    def total_amount(self):
        """Сума всіх збережених рахунків."""
        return sum(inv.amount for inv in self._by_number.values())
