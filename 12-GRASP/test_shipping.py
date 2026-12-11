from shipping import (LOCAL_COST, REMOTE_COST, Address, City, Customer,
                      Shipping)


def test_local_and_remote_cost():
    shipping = Shipping("Київ")
    kyiv = Customer("Ія", Address(City("Київ")))
    lviv = Customer("Іван", Address(City("Львів")))
    assert shipping.cost(kyiv) == LOCAL_COST
    assert shipping.cost(lviv) == REMOTE_COST


def test_delegate_returns_city_name():
    customer = Customer("Ія", Address(City("Одеса")))
    assert customer.city_name() == "Одеса"


def test_shipping_works_with_any_object_that_has_city_name():
    class Warehouse:
        def city_name(self):
            return "Київ"

    assert Shipping("Київ").cost(Warehouse()) == LOCAL_COST
    assert Shipping("Харків").cost(Warehouse()) == REMOTE_COST


def test_shipping_does_not_touch_address_or_city():
    class Spy:
        calls = []

        def city_name(self):
            Spy.calls.append("city_name")
            return "Київ"

        def __getattr__(self, name):
            raise AssertionError(f"зайве звернення до {name}")

    Shipping("Київ").cost(Spy())
    assert Spy.calls == ["city_name"]


def test_customer_hides_its_address():
    customer = Customer("Ія", Address(City("Київ")))
    assert not hasattr(customer, "address")
