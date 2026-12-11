import pytest

from generators import chunks, primes, take, windows


def tracked(log, count=10):
    """Джерело, що записує в log кожен виданий елемент."""
    for i in range(count):
        log.append(i)
        yield i


def test_chunks_values():
    assert list(chunks(range(5), 2)) == [(0, 1), (2, 3), (4,)]
    assert list(chunks([], 3)) == [] and list(chunks("abc", 5)) == [
        ("a", "b", "c")]


def test_windows_values():
    assert list(windows([1, 2, 3, 4], 2)) == [(1, 2), (2, 3), (3, 4)]
    assert list(windows([1, 2], 3)) == [] and list(windows("ab", 1)) == [
        ("a",), ("b",)]


def test_take_values():
    assert list(take(range(10), 3)) == [0, 1, 2]
    assert list(take([1], 5)) == [1] and list(take(range(5), 0)) == []


def test_primes_are_infinite_and_correct():
    assert list(take(primes(), 10)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_generators_do_nothing_until_iterated():
    log = []
    gens = [chunks(tracked(log), 3), windows(tracked(log), 2)]
    assert log == []
    next(gens[0])
    assert log == [0, 1, 2]


def test_chunks_reads_one_chunk_at_a_time():
    log = []
    gen = chunks(tracked(log), 2)
    next(gen)
    next(gen)
    assert log == [0, 1, 2, 3]


def test_take_does_not_read_extra_items():
    log = []
    assert list(take(tracked(log), 3)) == [0, 1, 2]
    assert log == [0, 1, 2]


def test_windows_works_on_infinite_input():
    assert list(take(windows(primes(), 2), 2)) == [(2, 3), (3, 5)]


@pytest.mark.parametrize("func", [chunks, windows])
@pytest.mark.parametrize("size, error", [(0, ValueError), (-1, ValueError),
                                         ("2", TypeError)])
def test_invalid_size_fails_immediately(func, size, error):
    with pytest.raises(error):
        func([1, 2], size)


def test_take_rejects_negative():
    with pytest.raises(ValueError):
        take([1], -1)
