"""Задача 4.3: проміжок часу «години:хвилини:секунди»."""
from functools import total_ordering

from validators import require_int, require_non_negative

SECONDS_IN_MINUTE = 60
SECONDS_IN_HOUR = 3600


def _whole(value, name):
    """Повернути value, якщо це невід'ємне ціле число."""
    return require_non_negative(require_int(value, name), name)


@total_ordering
class Time:
    """Час у годинах, хвилинах і секундах із нормалізацією.

    Time(0, 75, 90) стає 01:16:30. Це тривалість: години не обертаються
    по колу доби, а різниця не опускається нижче 00:00:00.
    """

    def __init__(self, hours=0, minutes=0, seconds=0):
        """Створити час; від'ємні значення дають ValueError."""
        self._total = (_whole(hours, "hours") * SECONDS_IN_HOUR
                       + _whole(minutes, "minutes") * SECONDS_IN_MINUTE
                       + _whole(seconds, "seconds"))

    @property
    def hours(self):
        """Повні години."""
        return self._total // SECONDS_IN_HOUR

    @property
    def minutes(self):
        """Хвилини (0..59)."""
        return self._total % SECONDS_IN_HOUR // SECONDS_IN_MINUTE

    @property
    def seconds(self):
        """Секунди (0..59)."""
        return self._total % SECONDS_IN_MINUTE

    @property
    def total_seconds(self):
        """Усього секунд."""
        return self._total

    def __add__(self, other):
        """Сума двох проміжків часу."""
        if not isinstance(other, Time):
            return NotImplemented
        return Time(seconds=self._total + other._total)

    def __sub__(self, other):
        """Різниця, але не нижче 00:00:00."""
        if not isinstance(other, Time):
            return NotImplemented
        return Time(seconds=max(0, self._total - other._total))

    def __eq__(self, other):
        """Рівність за кількістю секунд."""
        if not isinstance(other, Time):
            return NotImplemented
        return self._total == other._total

    def __lt__(self, other):
        """Менше за кількістю секунд."""
        if not isinstance(other, Time):
            return NotImplemented
        return self._total < other._total

    def __hash__(self):
        """Хеш узгоджений з рівністю."""
        return hash(self._total)

    def __str__(self):
        """Формат ГГ:ХХ:СС."""
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Time({self.hours}, {self.minutes}, {self.seconds})"


if __name__ == "__main__":
    a, b = Time(0, 75, 90), Time(seconds=45)
    print(a, b, a + b, b - a)  # 01:16:30 00:00:45 01:17:15 00:00:00
    print(a > b, hash(Time(1, 16, 30)) == hash(a), repr(b))
