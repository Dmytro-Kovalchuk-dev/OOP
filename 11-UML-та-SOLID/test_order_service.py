import pytest

from order_service import (FakeNotifier, InMemoryRepository, Notifier,
                           Order, OrderRepository, OrderService)


def make():
    repo, notifier = InMemoryRepository(), FakeNotifier()
    return OrderService(repo, notifier), repo, notifier


def test_order_is_saved_and_customer_notified():
    service, repo, notifier = make()
    order = Order(1, 100)
    assert service.place(order) == 1
    assert repo.orders == [order]
    assert notifier.messages == ["Замовлення №1 прийнято"]


def test_failing_repository_means_no_notification():
    class BrokenRepository(OrderRepository):
        def save(self, order):
            raise IOError("БД недоступна")

    notifier = FakeNotifier()
    service = OrderService(BrokenRepository(), notifier)
    with pytest.raises(IOError):
        service.place(Order(1, 1))
    assert notifier.messages == []


def test_new_implementation_plugs_in_without_changing_service():
    class CountingNotifier(Notifier):
        count = 0

        def send(self, message):
            CountingNotifier.count += 1

    service = OrderService(InMemoryRepository(), CountingNotifier())
    service.place(Order(1, 1))
    service.place(Order(2, 1))
    assert CountingNotifier.count == 2


@pytest.mark.parametrize("repo, notifier", [
    (object(), FakeNotifier()), (InMemoryRepository(), object()),
    (None, None)])
def test_dependencies_must_be_abstractions(repo, notifier):
    with pytest.raises(TypeError):
        OrderService(repo, notifier)


def test_abstractions_cannot_be_instantiated():
    with pytest.raises(TypeError):
        OrderRepository()
    with pytest.raises(TypeError):
        Notifier()


def test_invalid_order_rejected():
    with pytest.raises(ValueError):
        Order(1, -5)
    with pytest.raises(TypeError):
        Order("1", 5)
