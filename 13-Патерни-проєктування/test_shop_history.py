import pytest

from fakes import Recorder
from history import History, HistoryError
from shop_cart import Cart
from shop_commands import AddCommand, RemoveCommand


def test_history_undo_and_redo(goods):
    cart = Cart()
    history = History(cart)
    history.execute(AddCommand(goods[0]))
    history.execute(AddCommand(goods[1]))
    history.execute(RemoveCommand(goods[0]))
    assert cart.items() == (goods[1],)
    history.undo()
    assert set(cart.items()) == set(goods)
    history.undo()
    history.undo()
    assert cart.items() == () and cart.total() == 0
    with pytest.raises(HistoryError):
        history.undo()
    history.redo()
    assert cart.items() == (goods[0],)


def test_undo_also_notifies_listeners(goods):
    cart, recorder = Cart(), Recorder()
    cart.subscribe(recorder)
    history = History(cart)
    history.execute(AddCommand(goods[0]))
    history.undo()
    assert recorder.events == [("added", "Кобзар"), ("removed", "Кобзар")]
