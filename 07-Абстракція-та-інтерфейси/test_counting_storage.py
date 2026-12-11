import pytest

from counting_storage import CountingStorage
from storage import MemoryStorage, Storage, backup


def test_starts_with_zero_counters():
    counting = CountingStorage(MemoryStorage())
    assert counting.counts == {"save": 0, "load": 0, "delete": 0, "keys": 0}
    assert counting.total == 0


def test_counts_each_kind_of_operation():
    counting = CountingStorage(MemoryStorage())
    counting.save("a", 1)
    counting.save("b", 2)
    counting.load("a")
    counting.keys()
    counting.delete("a")
    assert counting.counts == {"save": 2, "load": 1, "delete": 1, "keys": 1}
    assert counting.total == 5


def test_delegates_to_the_wrapped_storage():
    inner = MemoryStorage()
    counting = CountingStorage(inner)
    counting.save("a", 1)
    assert inner.load("a") == 1
    assert counting.load("a") == 1
    assert counting.keys() == ["a"]


def test_failed_calls_are_counted_and_errors_pass_through():
    counting = CountingStorage(MemoryStorage())
    with pytest.raises(KeyError):
        counting.load("немає")
    with pytest.raises(KeyError):
        counting.delete("немає")
    assert counting.counts["load"] == 1 and counting.counts["delete"] == 1


def test_counts_property_returns_a_copy():
    counting = CountingStorage(MemoryStorage())
    counting.counts["save"] = 100
    assert counting.total == 0


def test_backup_operations_are_counted():
    src = CountingStorage(MemoryStorage())
    src.save("a", 1)
    src.save("b", 2)
    backup(src, MemoryStorage())
    assert src.counts == {"save": 2, "load": 2, "delete": 0, "keys": 1}


def test_isinstance_and_wrapping_a_wrapper():
    counting = CountingStorage(MemoryStorage())
    assert isinstance(counting, Storage)
    outer = CountingStorage(counting)
    outer.save("a", 1)
    assert outer.total == 1 and counting.total == 1


def test_wrappers_have_independent_counters():
    inner = MemoryStorage()
    a, b = CountingStorage(inner), CountingStorage(inner)
    a.save("x", 1)
    assert (a.total, b.total) == (1, 0)


@pytest.mark.parametrize("bad", [{}, None, "storage", object()])
def test_inner_must_be_a_storage(bad):
    with pytest.raises(TypeError):
        CountingStorage(bad)
