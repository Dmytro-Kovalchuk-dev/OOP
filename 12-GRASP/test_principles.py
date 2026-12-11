import importlib

import pytest

EXPECTED = {
    "order": ("Product", "OrderLine", "Order"),
    "course": ("Course",), "shipping": ("Customer", "Shipping"),
    "tickets": ("Ticket",), "invoices": ("InvoiceRepository",),
    "chat": ("ChatRoom",), "money": ("Money",),
    "rates": ("RateProvider",), "cinema": ("Session",),
    "booking_repository": ("BookingRepository",),
    "booking_controller": ("BookingController",),
    "todo_controller": ("TodoController",), "pricing": ("PriceRule",),
}
PRINCIPLES = ("Information Expert", "Creator", "Controller",
              "Low Coupling", "Polymorphism", "Pure Fabrication",
              "Indirection", "Protected Variations")


@pytest.mark.parametrize("module, names", EXPECTED.items())
def test_class_docstring_names_a_grasp_principle(module, names):
    mod = importlib.import_module(module)
    for name in names:
        doc = getattr(mod, name).__doc__
        assert any(p in doc for p in PRINCIPLES), name


def test_high_cohesion_is_stated_in_tools():
    import tools
    assert "High Cohesion" in tools.__doc__
