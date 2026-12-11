import pytest

from iterators import Countdown, Fibonacci


def test_fibonacci_values():
    assert list(Fibonacci(8)) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_fibonacci_edge_sizes():
    assert list(Fibonacci(0)) == [] and list(Fibonacci(1)) == [0]


def test_fibonacci_is_exhausted_after_one_pass():
    fib = Fibonacci(3)
    assert list(fib) == [0, 1, 1]
    assert list(fib) == []
    with pytest.raises(StopIteration):
        next(fib)


def test_fibonacci_is_its_own_iterator():
    fib = Fibonacci(3)
    assert iter(fib) is fib and next(fib) == 0


def test_countdown_can_be_iterated_many_times():
    countdown = Countdown(3)
    assert list(countdown) == [3, 2, 1]
    assert list(countdown) == [3, 2, 1]
    assert sum(countdown) == 6


def test_countdown_iterators_are_independent():
    countdown = Countdown(3)
    first, second = iter(countdown), iter(countdown)
    assert next(first) == 3 and next(first) == 2 and next(second) == 3


def test_countdown_empty_and_membership():
    assert list(Countdown(0)) == [] and 2 in Countdown(3)


@pytest.mark.parametrize("cls", [Fibonacci, Countdown])
def test_invalid_n(cls):
    with pytest.raises(ValueError):
        cls(-1)
    with pytest.raises(TypeError):
        cls("3")
    with pytest.raises(TypeError):
        cls(2.5)
