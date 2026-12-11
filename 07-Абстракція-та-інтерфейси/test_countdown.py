from collections.abc import Sequence

import pytest

from countdown import Countdown


def test_it_is_a_sequence_but_the_abstract_one_cannot_be_created():
    assert isinstance(Countdown(3), Sequence)
    with pytest.raises(TypeError):
        Sequence()


def test_only_len_and_getitem_are_defined_by_the_class():
    skip = ("__", "_abc")
    own = {n for n in vars(Countdown) if not n.startswith(skip)}
    assert own == set()
    assert "__len__" in vars(Countdown) and "__getitem__" in vars(Countdown)
    for free in ("index", "count", "__iter__", "__contains__"):
        assert free not in vars(Countdown)


def test_len_and_indexing():
    c = Countdown(5)
    assert len(c) == 5
    assert (c[0], c[1], c[4]) == (5, 4, 1)
    assert (c[-1], c[-5]) == (1, 5)


def test_iteration_comes_for_free():
    assert list(Countdown(3)) == [3, 2, 1]
    assert [x * 2 for x in Countdown(3)] == [6, 4, 2]
    assert list(reversed(Countdown(3))) == [1, 2, 3]


def test_in_index_and_count_come_for_free():
    c = Countdown(5)
    assert 3 in c and 5 in c and 1 in c
    assert 0 not in c and 6 not in c and "3" not in c
    assert c.index(5) == 0 and c.index(1) == 4
    assert c.count(4) == 1 and c.count(9) == 0


def test_index_of_missing_value_raises_value_error():
    with pytest.raises(ValueError):
        Countdown(3).index(10)


def test_countdown_of_zero_is_empty():
    c = Countdown(0)
    assert len(c) == 0 and list(c) == [] and not c
    with pytest.raises(IndexError):
        c[0]


def test_countdown_of_one_boundary():
    assert list(Countdown(1)) == [1]


@pytest.mark.parametrize("index", [3, -4, 100])
def test_index_out_of_range_raises_index_error(index):
    with pytest.raises(IndexError):
        Countdown(3)[index]


def test_non_integer_index_rejected():
    with pytest.raises(TypeError):
        Countdown(3)["1"]
    with pytest.raises(TypeError):
        Countdown(3)[1.5]


def test_invalid_n_rejected():
    with pytest.raises(ValueError):
        Countdown(-1)
    for bad in ("3", 2.5, None, True):
        with pytest.raises(TypeError):
            Countdown(bad)
