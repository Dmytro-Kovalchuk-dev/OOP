import pytest

from product import Product


def test_final_price_without_discount():
    assert Product("Мишка", 500).final_price() == 500


def test_final_price_with_discount():
    assert Product("Мишка", 500, 20).final_price() == pytest.approx(400)


def test_total_uses_discount():
    p = Product("Кабель", 100, 50)
    assert p.total(3) == pytest.approx(150)
    assert p.total(0) == 0


@pytest.mark.parametrize("percent", [0, 100])
def test_discount_boundaries(percent):
    p = Product("А", 80)
    p.set_discount(percent)
    assert p.discount == percent


def test_full_discount_is_free():
    assert Product("А", 80, 100).final_price() == 0


@pytest.mark.parametrize("percent", [-1, 101])
def test_discount_out_of_range_rejected(percent):
    with pytest.raises(ValueError):
        Product("А", 80).set_discount(percent)


def test_products_are_independent():
    a, b = Product("А", 100), Product("Б", 100)
    a.set_discount(50)
    assert b.final_price() == 100


def test_invalid_data_rejected():
    with pytest.raises(ValueError):
        Product("А", -1)
    with pytest.raises(ValueError):
        Product("А", 10).total(-2)
    with pytest.raises(TypeError):
        Product("А", "10")
