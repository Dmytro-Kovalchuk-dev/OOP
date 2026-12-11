"""Задача 6.4: платіжні методи з різними комісіями."""
from validators import require_positive

CARD_RATE = 0.015
PAYPAL_RATE = 0.03
PAYPAL_FIXED_FEE = 5
CRYPTO_RATE = 0.005
DECIMALS = 2


class PaymentMethod:
    """Платіжний метод; єдиний публічний інтерфейс — pay(amount)."""

    def pay(self, amount):
        """Платіж на суму amount: повертає (списано, комісія)."""
        fee = round(self._fee(require_positive(amount, "amount")), DECIMALS)
        return round(amount + fee, DECIMALS), fee

    def _fee(self, amount):
        """Комісія за платіж; реалізує нащадок."""
        raise NotImplementedError("_fee() має реалізувати нащадок")


class Card(PaymentMethod):
    """Банківська картка: комісія 1.5 %."""

    def _fee(self, amount):
        """1.5 % від суми."""
        return amount * CARD_RATE


class PayPal(PaymentMethod):
    """PayPal: комісія 3 % + 5 грн."""

    def _fee(self, amount):
        """3 % від суми плюс фіксовані 5 грн."""
        return amount * PAYPAL_RATE + PAYPAL_FIXED_FEE


class Crypto(PaymentMethod):
    """Криптовалюта: комісія 0.5 %."""

    def _fee(self, amount):
        """0.5 % від суми."""
        return amount * CRYPTO_RATE


def cheapest(methods, amount):
    """Метод із найменшою комісією за amount (перший із рівних)."""
    options = list(methods)
    if not options:
        raise ValueError("список платіжних методів порожній")
    return min(options, key=lambda method: method.pay(amount)[1])


if __name__ == "__main__":
    methods = [Card(), PayPal(), Crypto()]
    for method in methods:
        print(type(method).__name__, method.pay(1000))
    print(type(cheapest(methods, 1000)).__name__)  # Crypto
