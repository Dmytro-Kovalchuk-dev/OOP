import pytest

from interval import Interval, InvariantError


def test_valid_changes():
    interval = Interval(1, 5)
    interval.shift(2)
    interval.widen(1)
    interval.set_lo(0)
    interval.set_hi(10)
    assert (interval.lo, interval.hi) == (0, 10)


def test_degenerate_interval_is_allowed():
    interval = Interval(3, 3)
    assert interval.lo == interval.hi
    interval.widen(-0)
    assert (interval.lo, interval.hi) == (3, 3)


def test_constructor_rejects_broken_invariant():
    with pytest.raises(InvariantError) as info:
        Interval(5, 1)
    assert (info.value.lo, info.value.hi) == (5, 1)


def test_widen_negative_too_much_leaves_object_unchanged():
    interval = Interval(0, 4)
    with pytest.raises(InvariantError):
        interval.widen(-3)
    assert (interval.lo, interval.hi) == (0, 4)


def test_set_lo_above_hi_leaves_object_unchanged():
    interval = Interval(0, 4)
    with pytest.raises(InvariantError):
        interval.set_lo(5)
    with pytest.raises(InvariantError):
        interval.set_hi(-1)
    assert (interval.lo, interval.hi) == (0, 4)


def test_widen_to_exact_point_is_allowed():
    interval = Interval(0, 4)
    interval.widen(-2)
    assert (interval.lo, interval.hi) == (2, 2)


@pytest.mark.parametrize("bad", ["1", None, True])
def test_non_numbers_rejected_without_change(bad):
    interval = Interval(0, 1)
    with pytest.raises(TypeError):
        interval.shift(bad)
    with pytest.raises(TypeError):
        interval.set_lo(bad)
    assert (interval.lo, interval.hi) == (0, 1)


def test_bounds_are_read_only():
    interval = Interval(0, 1)
    with pytest.raises(AttributeError):
        interval.lo = 5
