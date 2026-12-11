import pytest

from order import Order, OrderLine, Product


def test_line_knows_its_subtotal():
    assert OrderLine(Product("чай", 20), 3).subtotal() == 60


def test_order_total_with_and_without_discount():
    plain, discounted = Order(), Order(10)
    for order in (plain, discounted):
        order.add(Product("чай", 20), 2)
        order.add(Product("кава", 50), 1)
    assert plain.total() == 90 and discounted.total() == 81


def test_empty_order_and_full_discount():
    assert Order().total() == 0
    full = Order(100)
    full.add(Product("чай", 20), 1)
    assert full.total() == 0


def test_internal_data_is_not_exposed():
    product, line = Product("чай", 20), OrderLine(Product("чай", 20), 1)
    assert not hasattr(product, "price") and not hasattr(line, "qty")
    assert not hasattr(Order(), "lines")


@pytest.mark.parametrize("qty, error", [(0, ValueError), (-1, ValueError),
                                        (1.5, TypeError)])
def test_invalid_quantity(qty, error):
    with pytest.raises(error):
        Order().add(Product("чай", 20), qty)


@pytest.mark.parametrize("discount", [-1, 101])
def test_invalid_discount(discount):
    with pytest.raises(ValueError):
        Order(discount)
