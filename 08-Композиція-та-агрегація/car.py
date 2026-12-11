"""Задача 8.1: Car складається з Engine (композиція)."""
from validators import require_non_negative, require_positive


class Engine:
    """Двигун: потужність і стан (запущений / зупинений).

    Зв'язок: частина Car (композиція) — існує лише всередині автомобіля.
    """

    def __init__(self, power):
        """Створити зупинений двигун потужністю power (к.с.)."""
        self._power = require_positive(power, "power")
        self._running = False

    @property
    def power(self):
        """Потужність двигуна."""
        return self._power

    @property
    def running(self):
        """True, якщо двигун запущено."""
        return self._running

    def start(self):
        """Запустити двигун."""
        self._running = True

    def stop(self):
        """Зупинити двигун."""
        self._running = False


class Car:
    """Автомобіль із власним двигуном та лічильником пробігу.

    Зв'язок: композиція. Car сам створює Engine, не віддає його назовні
    й не ділить з іншими об'єктами, тому керувати двигуном можна лише
    через методи автомобіля.
    """

    def __init__(self, power):
        """Створити автомобіль із двигуном потужністю power."""
        self._engine = Engine(power)
        self._mileage = 0

    @property
    def power(self):
        """Потужність двигуна автомобіля."""
        return self._engine.power

    @property
    def engine_running(self):
        """True, якщо двигун працює."""
        return self._engine.running

    @property
    def mileage(self):
        """Загальний пробіг у кілометрах."""
        return self._mileage

    def start(self):
        """Запустити двигун (делегує Engine)."""
        self._engine.start()

    def stop(self):
        """Зупинити двигун (делегує Engine)."""
        self._engine.stop()

    def drive(self, km):
        """Проїхати km кілометрів; RuntimeError, якщо двигун вимкнено."""
        require_non_negative(km, "km")
        if not self._engine.running:
            raise RuntimeError("двигун не запущено")
        self._mileage += km
