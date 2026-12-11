import pytest

from observers import AlertObserver, PriceLogger
from stock import Observer, Stock


def test_logger_records_history():
    stock, logger = Stock("AAPL", 100), PriceLogger()
    stock.attach(logger)
    stock.set_price(110)
    stock.set_price(90)
    assert logger.history == (("AAPL", 110), ("AAPL", 90))
    assert stock.price == 90


def test_alert_fires_only_above_threshold():
    stock, alert = Stock("AAPL", 100), AlertObserver(120)
    stock.attach(alert)
    stock.set_price(120)
    stock.set_price(121)
    assert alert.alerts == ("AAPL: 121 > 120",)


def test_detach_stops_notifications():
    stock, logger = Stock("X", 1), PriceLogger()
    stock.attach(logger)
    stock.detach(logger)
    stock.set_price(2)
    assert logger.history == ()


def test_several_observers_get_the_same_event():
    stock, first, second = Stock("X", 1), PriceLogger(), PriceLogger()
    stock.attach(first)
    stock.attach(second)
    stock.set_price(5)
    assert first.history == second.history == (("X", 5),)


def test_new_observer_without_changing_existing_code():
    class Counter(Observer):
        count = 0

        def update(self, symbol, price):
            self.count += 1

    stock, counter = Stock("X", 1), Counter()
    stock.attach(counter)
    stock.set_price(2)
    stock.set_price(3)
    assert counter.count == 2


def test_observer_may_detach_itself_during_update():
    stock = Stock("X", 1)

    class OneShot(Observer):
        def update(self, symbol, price):
            stock.detach(self)

    stock.attach(OneShot())
    stock.set_price(2)
    stock.set_price(3)


def test_invalid_usage():
    stock, logger = Stock("X", 1), PriceLogger()
    stock.attach(logger)
    with pytest.raises(ValueError):
        stock.attach(logger)
    with pytest.raises(ValueError):
        stock.detach(PriceLogger())
    with pytest.raises(TypeError):
        stock.attach("не спостерігач")
    with pytest.raises(ValueError):
        stock.set_price(0)
