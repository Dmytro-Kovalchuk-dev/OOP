import pytest

from shop_products import ProductFactory


@pytest.fixture
def goods():
    """Книга (ПДВ 7 %) і навушники (ПДВ 20 %)."""
    factory = ProductFactory()
    return (factory.create("book", "Кобзар", 100),
            factory.create("electronics", "Навушники", 1000))
