"""Задача 12.10 (частина 2): Session, Booking, SeatError."""
from pricing import PriceRule
from validators import require_int, require_text


class SeatError(Exception):
    """Місце недоступне; seat — номер, reason — причина."""

    def __init__(self, seat, reason):
        super().__init__(f"місце {seat}: {reason}")
        self.seat = seat
        self.reason = reason


class Booking:
    """Незмінне бронювання: сеанс, місце, ціна."""

    def __init__(self, session_title, seat, price):
        """Створити запис про бронювання."""
        self._session_title = session_title
        self._seat = seat
        self._price = price

    @property
    def seat(self):
        """Номер місця."""
        return self._seat

    @property
    def price(self):
        """Сплачена ціна."""
        return self._price


class Session:
    """Сеанс. Information Expert: знає свої місця, які зайняті;
    Creator: створює Booking, бо має всі потрібні дані."""

    def __init__(self, title, seats, rule):
        """Створити сеанс із seats місцями (1..seats) і правилом ціни."""
        self._title = require_text(title, "title")
        if require_int(seats, "seats") <= 0:
            raise ValueError("seats має бути додатним")
        if not isinstance(rule, PriceRule):
            raise TypeError("rule має бути PriceRule")
        self._seats, self._rule, self._taken = seats, rule, set()

    def free_count(self):
        """Кількість вільних місць."""
        return self._seats - len(self._taken)

    def reserve(self, seat):
        """Забронювати місце; SeatError, якщо його немає або зайняте."""
        if (isinstance(seat, bool) or not isinstance(seat, int)
                or not 1 <= seat <= self._seats):
            raise SeatError(seat, "такого місця немає")
        if seat in self._taken:
            raise SeatError(seat, "уже зайняте")
        self._taken.add(seat)
        return Booking(self._title, seat, self._rule.price(seat))
