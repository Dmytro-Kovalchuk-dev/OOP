import pytest

from sorted_list import SortedList


def test_always_sorted():
    items = SortedList([5, 1, 3])
    items.add(4)
    items.add(0)
    items.add(9)
    assert list(items) == [0, 1, 3, 4, 5, 9]


def test_contains_uses_exact_values():
    items = SortedList([1, 3, 5])
    assert 3 in items and 4 not in items and 0 not in items
    assert 6 not in items and 3 not in SortedList()


def test_remove_one_occurrence():
    items = SortedList([1, 2, 2, 3])
    items.remove(2)
    assert list(items) == [1, 2, 3] and len(items) == 3


def test_remove_missing_raises_value_error():
    items = SortedList([1])
    with pytest.raises(ValueError):
        items.remove(2)
    with pytest.raises(ValueError):
        SortedList().remove(1)
    assert list(items) == [1]


def test_len_getitem_and_slices():
    items = SortedList("cab")
    assert len(items) == 3 and items[0] == "a" and items[-1] == "c"
    assert items[1:] == ["b", "c"]
    with pytest.raises(IndexError):
        items[3]


def test_iteration_repeats_and_reversed_works():
    items = SortedList([2, 1])
    assert list(items) == list(items) == [1, 2]
    assert list(reversed(items)) == [2, 1]


def test_repr():
    assert repr(SortedList([2, 1])) == "SortedList([1, 2])"
    assert repr(SortedList()) == "SortedList([])"


def test_strings_and_incomparable_values():
    items = SortedList(["б", "а"])
    with pytest.raises(TypeError):
        items.add(5)
    assert list(items) == ["а", "б"]


def test_source_list_is_not_modified():
    source = [3, 1, 2]
    SortedList(source)
    assert source == [3, 1, 2]
