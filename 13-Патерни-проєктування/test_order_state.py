import pytest

from order_state import Order
from states import (Delivered, InvalidTransition, State)


def walk(order, *actions):
    for action in actions:
        getattr(order, action)()


def test_happy_path():
    order = Order()
    assert order.state == "new"
    states = []
    for action in ("pay", "ship", "deliver"):
        getattr(order, action)()
        states.append(order.state)
    assert states == ["paid", "shipped", "delivered"]


@pytest.mark.parametrize("actions", [(), ("pay",)])
def test_cancel_allowed_from_new_and_paid(actions):
    order = Order()
    walk(order, *actions)
    order.cancel()
    assert order.state == "cancelled"


@pytest.mark.parametrize("actions", [("pay", "ship"),
                                     ("pay", "ship", "deliver"),
                                     ("cancel",)])
def test_cancel_forbidden_later(actions):
    order = Order()
    walk(order, *actions)
    before = order.state
    with pytest.raises(InvalidTransition) as info:
        order.cancel()
    assert info.value.state == before and info.value.action == "cancel"
    assert order.state == before


@pytest.mark.parametrize("action", ["ship", "deliver"])
def test_cannot_skip_steps(action):
    order = Order()
    with pytest.raises(InvalidTransition):
        getattr(order, action)()
    assert order.state == "new"


def test_terminal_states_allow_nothing():
    for order in (Order(Delivered()),):
        for action in ("pay", "ship", "deliver", "cancel"):
            with pytest.raises(InvalidTransition):
                getattr(order, action)()


def test_new_state_without_changing_existing_classes():
    class Returned(State):
        NAME = "returned"

    class ReturnableDelivered(Delivered):
        def cancel(self):
            return Returned()

    order = Order(ReturnableDelivered())
    order.cancel()
    assert order.state == "returned"
