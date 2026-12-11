"""Задача 10.5: ледачі генератори chunks, windows, take, primes."""
from collections import deque
from itertools import islice, takewhile

from validators import require_int


def _require_size(value, name):
    """Перевірити, що value — додатне ціле."""
    if require_int(value, name) <= 0:
        raise ValueError(f"{name} має бути додатним")
    return value


def _chunks(iterable, n):
    iterator = iter(iterable)
    chunk = tuple(islice(iterator, n))
    while chunk:
        yield chunk
        chunk = tuple(islice(iterator, n))


def chunks(iterable, n):
    """Ледачо віддає кортежі по n елементів (останній може бути коротшим).

    Аргументи перевіряються одразу, самі дані читаються лише при обході.
    """
    return _chunks(iterable, _require_size(n, "n"))


def _windows(iterable, k):
    window = deque(maxlen=k)
    for item in iterable:
        window.append(item)
        if len(window) == k:
            yield tuple(window)


def windows(iterable, k):
    """Ковзні вікна довжини k у вигляді кортежів."""
    return _windows(iterable, _require_size(k, "k"))


def take(iterable, n):
    """Перші n елементів; зайвого з джерела не читає."""
    if require_int(n, "n") < 0:
        raise ValueError("n не може бути від'ємним")
    return islice(iterable, n)


def primes():
    """Нескінченна послідовність простих чисел 2, 3, 5, 7, …"""
    found = []
    candidate = 2
    while True:
        limit = takewhile(lambda p: p * p <= candidate, found)
        if all(candidate % p for p in limit):
            found.append(candidate)
            yield candidate
        candidate += 1
