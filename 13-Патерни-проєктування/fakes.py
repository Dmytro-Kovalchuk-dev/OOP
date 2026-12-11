"""Підставні об'єкти для тестів магазину."""
from shop_cart import CartListener


class Recorder(CartListener):
    """Слухач, що запам'ятовує пари (вид події, назва товару)."""

    def __init__(self):
        self.events = []

    def on_event(self, event):
        self.events.append((event.kind, event.product.name))
