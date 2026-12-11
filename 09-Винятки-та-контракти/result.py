"""Задача 9.9: Result (ok / err) і функції, що його повертають."""


class Result:
    """Результат операції: або значення (ok), або виняток (err)."""

    def __init__(self, value=None, error=None):
        """Службовий: користуйтеся Result.ok() і Result.err()."""
        self._value = value
        self._error = error

    @classmethod
    def ok(cls, value):
        """Успішний результат зі значенням value."""
        return cls(value=value)

    @classmethod
    def err(cls, error):
        """Невдалий результат; error має бути винятком."""
        if not isinstance(error, Exception):
            raise TypeError("error має бути винятком")
        return cls(error=error)

    def is_ok(self):
        """True, якщо результат успішний."""
        return self._error is None

    def map(self, fn):
        """Застосувати fn до значення; err лишається без змін."""
        return Result.ok(fn(self._value)) if self.is_ok() else self

    def unwrap(self):
        """Повернути значення або кинути збережений виняток."""
        if self._error is not None:
            raise self._error
        return self._value

    def unwrap_or(self, default):
        """Повернути значення або default для err."""
        return self._value if self.is_ok() else default

    def __repr__(self):
        if self.is_ok():
            return f"Result.ok({self._value!r})"
        return f"Result.err({self._error!r})"


def safe_div(a, b):
    """a / b у вигляді Result (ділення на нуль і не-числа → err)."""
    try:
        return Result.ok(a / b)
    except (ZeroDivisionError, TypeError) as error:
        return Result.err(error)


def parse_int(s):
    """int(s) у вигляді Result (некоректний рядок → err)."""
    try:
        return Result.ok(int(s))
    except (ValueError, TypeError) as error:
        return Result.err(error)
