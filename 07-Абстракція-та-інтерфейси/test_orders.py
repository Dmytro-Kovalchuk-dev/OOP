import io

import pytest

from loggers import ListLogger, NullLogger, StreamLogger
from orders import OrderService


def make(stock=None):
    logger = ListLogger()
    return OrderService(logger, stock or {"яблука": 5}), logger


def test_successful_order_is_logged_as_info():
    service, logger = make()
    assert service.place_order("яблука", 2) == 1
    assert logger.lines == ["INFO: замовлення №1: яблука × 2"]
    assert service.stock_of("яблука") == 3


def test_order_ids_grow_only_on_success():
    service, _ = make()
    assert service.place_order("яблука", 1) == 1
    with pytest.raises(ValueError):
        service.place_order("яблука", 100)
    assert service.place_order("яблука", 1) == 2


def test_not_enough_stock_is_logged_as_error_and_raised():
    service, logger = make()
    with pytest.raises(ValueError):
        service.place_order("яблука", 10)
    assert len(logger.lines) == 1
    assert logger.lines[0].startswith("ERROR: замовлення відхилено")
    assert service.stock_of("яблука") == 5


def test_whole_stock_can_be_ordered_but_not_more():
    service, _ = make()
    service.place_order("яблука", 5)
    assert service.stock_of("яблука") == 0
    with pytest.raises(ValueError):
        service.place_order("яблука", 1)


def test_unknown_item_is_an_error():
    service, logger = make()
    with pytest.raises(ValueError):
        service.place_order("банани", 1)
    assert logger.lines[0].startswith("ERROR")


@pytest.mark.parametrize("item, quantity, error", [
    ("яблука", 0, ValueError), ("яблука", -1, ValueError),
    ("", 1, ValueError), ("яблука", "2", TypeError),
    ("яблука", 1.5, TypeError), ("яблука", True, TypeError),
])
def test_invalid_orders_are_logged_and_raised(item, quantity, error):
    service, logger = make()
    with pytest.raises(error):
        service.place_order(item, quantity)
    assert [line[:5] for line in logger.lines] == ["ERROR"]
    assert service.stock_of("яблука") == 5


@pytest.mark.parametrize("factory", [
    ListLogger, lambda: StreamLogger(io.StringIO()), NullLogger])
def test_service_works_with_any_logger_implementation(factory):
    service = OrderService(factory(), {"яблука": 5})
    assert service.place_order("яблука", 1) == 1


def test_stream_logger_receives_both_kinds_of_records():
    stream = io.StringIO()
    service = OrderService(StreamLogger(stream), {"а": 1})
    service.place_order("а", 1)
    with pytest.raises(ValueError):
        service.place_order("а", 1)
    lines = stream.getvalue().splitlines()
    assert [x.split(":")[0] for x in lines] == ["INFO", "ERROR"]


def test_stock_is_copied():
    stock = {"яблука": 5}
    service = OrderService(ListLogger(), stock)
    stock["яблука"] = 0
    assert service.stock_of("яблука") == 5


@pytest.mark.parametrize("bad", [None, "logger", object(), print])
def test_logger_must_be_a_logger(bad):
    with pytest.raises(TypeError):
        OrderService(bad, {})


def test_invalid_stock_rejected():
    with pytest.raises(ValueError):
        OrderService(ListLogger(), {"а": -1})
    with pytest.raises(TypeError):
        OrderService(ListLogger(), {"а": 1.5})
