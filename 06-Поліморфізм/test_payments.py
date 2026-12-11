import pytest

from payments import Card, Crypto, PayPal, PaymentMethod, cheapest


def test_pay_returns_charged_amount_and_fee():
    assert Card().pay(1000) == pytest.approx((1015.0, 15.0))
    assert PayPal().pay(1000) == pytest.approx((1035.0, 35.0))
    assert Crypto().pay(1000) == pytest.approx((1005.0, 5.0))


def test_paypal_fixed_part_dominates_small_amounts():
    assert PayPal().pay(10) == pytest.approx((15.3, 5.3))


def test_fee_is_rounded_to_kopecks():
    assert Card().pay(100.10) == pytest.approx((101.6, 1.5))
    assert Card().pay(0.01) == (0.01, 0.0)


def test_all_methods_share_one_interface():
    for method in (Card(), PayPal(), Crypto()):
        assert isinstance(method, PaymentMethod)
        charged, fee = method.pay(200)
        assert charged == pytest.approx(200 + fee)


def test_cheapest_of_the_three_methods():
    methods = [Card(), PayPal(), Crypto()]
    assert isinstance(cheapest(methods, 1000), Crypto)
    assert isinstance(cheapest(methods, 10), Crypto)


def test_cheapest_depends_on_the_amount():
    class Flat(PaymentMethod):
        def _fee(self, amount):
            return 1

    methods = [Card(), Flat()]
    assert isinstance(cheapest(methods, 10), Card)
    assert isinstance(cheapest(methods, 1000), Flat)


def test_cheapest_picks_first_among_equal_fees():
    first, second = Card(), Card()
    assert cheapest([first, second], 100) is first


def test_cheapest_of_empty_list_rejected():
    with pytest.raises(ValueError):
        cheapest([], 100)


@pytest.mark.parametrize("amount", [0, -5])
def test_non_positive_amount_rejected(amount):
    with pytest.raises(ValueError):
        Card().pay(amount)
    with pytest.raises(ValueError):
        cheapest([Card()], amount)


def test_wrong_amount_type_rejected():
    with pytest.raises(TypeError):
        Crypto().pay("100")


def test_base_method_is_abstract():
    with pytest.raises(NotImplementedError):
        PaymentMethod().pay(10)
