"""Задача 7.7 (частина 2): сервіс замовлень, що залежить лише від Logger."""
from loggers import Logger
from validators import (
    require_int, require_non_negative, require_positive, require_text,
)


class OrderService:
    """Приймає замовлення на товари зі складу й логує кожне з них.

    Залежить лише від абстракції Logger: успіх — INFO, відмова — ERROR.
    """

    def __init__(self, logger, stock):
        """Створити сервіс; stock — словник «товар → залишок»."""
        if not isinstance(logger, Logger):
            raise TypeError("logger має бути логером (Logger)")
        self._logger = logger
        self._stock = {
            require_text(item, "товар"): require_non_negative(
                require_int(qty, "залишок"), "залишок")
            for item, qty in stock.items()
        }
        self._last_id = 0

    def stock_of(self, item):
        """Поточний залишок товару (0, якщо товару немає)."""
        return self._stock.get(item, 0)

    def place_order(self, item, quantity):
        """Оформити замовлення й повернути його номер.

        Некоректні дані чи нестача товару логуються як ERROR, після чого
        помилка (ValueError або TypeError) передається далі.
        """
        try:
            self._reserve(item, quantity)
        except (TypeError, ValueError) as error:
            self._logger.log("ERROR", f"замовлення відхилено: {error}")
            raise
        self._last_id += 1
        text = f"замовлення №{self._last_id}: {item} × {quantity}"
        self._logger.log("INFO", text)
        return self._last_id

    def _reserve(self, item, quantity):
        """Перевірити дані та зарезервувати товар зі складу."""
        require_text(item, "item")
        amount = require_positive(require_int(quantity, "quantity"),
                                  "quantity")
        available = self.stock_of(item)
        if available < amount:
            raise ValueError(
                f"товару {item!r} бракує: є {available}, треба {amount}")
        self._stock[item] = available - amount


if __name__ == "__main__":
    from loggers import ListLogger

    log = ListLogger()
    service = OrderService(log, {"яблука": 5})
    service.place_order("яблука", 2)
    try:
        service.place_order("яблука", 10)
    except ValueError:
        pass
    print(*log.lines, sep="\n")
