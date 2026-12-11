import pytest

from fakes import Recorder
from shop_cart import Cart
from shop_pricing import Discount, GiftWrap, NoDiscount, PercentOff
from shop_products import Product, ProductFactory


def test_factory_applies_different_vat(goods):
    book, phone = goods
    assert (book.gross(), phone.gross()) == (107, 1200)
    with pytest.raises(ValueError):
        ProductFactory().create("food", "x", 1)


def test_new_product_kind_without_changing_factory():
    factory = ProductFactory()
    factory.register("food", lambda name, price: Product(name, price, 0.14))
    assert factory.create("food", "Хліб", 100).gross() == 114


def test_cart_total_and_listener_events(goods):
    cart, recorder = Cart(), Recorder()
    cart.subscribe(recorder)
    for product in goods:
        cart.add(product)
    cart.remove(goods[0])
    assert cart.total() == 1200 and len(cart.items()) == 1
    assert recorder.events == [("added", "Кобзар"), ("added", "Навушники"),
                               ("removed", "Кобзар")]


def test_discount_strategy_and_gift_wrap_decorator(goods):
    cart = Cart(PercentOff(10))
    cart.add(goods[1])
    assert cart.total() == 1080
    cart.set_discount(GiftWrap(PercentOff(10), 30))
    assert cart.total() == 1110
    cart.set_discount(GiftWrap(NoDiscount(), 30))
    assert cart.total() == 1230


def test_new_discount_without_changing_existing_code(goods):
    class FixedOff(Discount):
        def apply(self, amount):
            return amount - 100

    cart = Cart(FixedOff())
    cart.add(goods[1])
    assert cart.total() == 1100


def test_invalid_usage(goods):
    cart = Cart()
    with pytest.raises(ValueError):
        cart.remove(goods[0])
    with pytest.raises(TypeError):
        cart.add("книга")
    with pytest.raises(TypeError):
        cart.subscribe(object())
    with pytest.raises(ValueError):
        PercentOff(101)
    with pytest.raises(TypeError):
        GiftWrap("знижка", 1)
