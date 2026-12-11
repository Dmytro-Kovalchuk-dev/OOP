import pytest

from orders import Order, OrderLine, Product

TEA, COFFEE = Product("чай", 20), Product("кава", 50.5)


def test_total_of_several_lines():
    order = Order()
    order.add(TEA, 2)
    order.add(COFFEE, 1)
    assert order.total() == 90.5 and len(order.lines()) == 2


def test_same_products_are_merged():
    order = Order()
    order.add(TEA, 2)
    order.add(Product("чай", 20), 3)
    assert [line.qty for line in order.lines()] == [5]
    assert order.total() == 100


def test_same_name_different_price_is_a_different_product():
    order = Order()
    order.add(TEA, 1)
    order.add(Product("чай", 25), 1)
    assert len(order.lines()) == 2


def test_empty_order():
    order = Order()
    assert order.lines() == () and order.total() == 0


def test_lines_is_a_read_only_tuple_of_immutable_lines():
    order = Order()
    order.add(TEA, 1)
    lines = order.lines()
    assert isinstance(lines, tuple)
    with pytest.raises(AttributeError):
        lines[0].qty = 100
    with pytest.raises(TypeError):
        lines[0] = OrderLine(TEA, 5)
    assert order.total() == 20


@pytest.mark.parametrize("qty, error", [(0, ValueError), (-1, ValueError),
                                        (1.5, TypeError), ("2", TypeError)])
def test_invalid_quantity_rejected(qty, error):
    order = Order()
    with pytest.raises(error):
        order.add(TEA, qty)
    assert order.lines() == ()


def test_failed_merge_keeps_state():
    order = Order()
    order.add(TEA, 2)
    with pytest.raises(ValueError):
        order.add(TEA, 0)
    assert order.lines()[0].qty == 2


def test_invalid_product_rejected():
    with pytest.raises(TypeError):
        Order().add("чай", 1)
    with pytest.raises(ValueError):
        Product("чай", -1)
