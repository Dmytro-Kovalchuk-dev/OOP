"""Демонстрація задач 13.6–13.10. Запуск: python demo_2.py"""
from counting import CountingStrategy
from editor import InsertCommand, TextEditor
from history import History
from observers import AlertObserver, PriceLogger
from order_state import Order
from shop_cart import Cart
from shop_commands import AddCommand
from shop_pricing import GiftWrap, PercentOff
from shop_products import ProductFactory
from sort_strategies import BubbleSort, MergeSort
from sorter import Sorter
from states import InvalidTransition
from stock import Stock


def demo_strategy():
    for algorithm in (BubbleSort, MergeSort):
        counting = CountingStrategy(algorithm())
        Sorter(counting).sort(list(range(20, 0, -1)))
        print("13.6", algorithm.__name__, counting.comparisons)


def demo_observer():
    stock, logger = Stock("AAPL", 100), PriceLogger()
    alert = AlertObserver(120)
    stock.attach(logger)
    stock.attach(alert)
    stock.set_price(130)
    print("13.7", logger.history, alert.alerts)


def demo_command():
    editor = TextEditor("Привіт")
    history = History(editor)
    history.execute(InsertCommand(6, "!"))
    history.undo()
    history.redo()
    print("13.8", editor.text)


def demo_state():
    order = Order()
    order.pay()
    order.ship()
    try:
        order.cancel()
    except InvalidTransition as error:
        print("13.9", order.state, error)


def demo_shop():
    cart = Cart(GiftWrap(PercentOff(10), 30))
    book = ProductFactory().create("book", "Кобзар", 100)
    history = History(cart)
    history.execute(AddCommand(book))
    print("13.10", cart.total())
    history.undo()
    print("13.10", cart.total())


if __name__ == "__main__":
    for demo in (demo_strategy, demo_observer, demo_command, demo_state,
                 demo_shop):
        demo()
