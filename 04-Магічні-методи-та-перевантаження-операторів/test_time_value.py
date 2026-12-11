import pytest

from time_value import Time


def test_normalization():
    t = Time(0, 75, 90)
    assert (t.hours, t.minutes, t.seconds) == (1, 16, 30)
    assert str(t) == "01:16:30"


def test_str_zero_padding_and_big_hours():
    assert str(Time()) == "00:00:00"
    assert str(Time(seconds=5)) == "00:00:05"
    assert str(Time(100)) == "100:00:00"


def test_add():
    assert Time(1, 30) + Time(0, 45, 30) == Time(2, 15, 30)


def test_sub_and_floor_at_zero():
    assert Time(1, 0, 0) - Time(0, 30, 0) == Time(0, 30, 0)
    assert Time(0, 0, 10) - Time(0, 1, 0) == Time()
    assert Time(1) - Time(1) == Time()


def test_operands_are_not_changed():
    a, b = Time(1), Time(0, 30)
    _ = a + b, a - b
    assert (a, b) == (Time(1), Time(0, 30))


def test_comparisons():
    short, long_ = Time(0, 59, 59), Time(1)
    assert short < long_ and short <= long_
    assert long_ > short and long_ >= short
    assert Time(0, 60) == Time(1)
    assert sorted([long_, short]) == [short, long_]


def test_hash_matches_equality():
    assert hash(Time(0, 60)) == hash(Time(1))
    assert len({Time(1), Time(0, 60), Time(2)}) == 2


@pytest.mark.parametrize("args", [(-1,), (0, -5), (0, 0, -1)])
def test_negative_values_rejected(args):
    with pytest.raises(ValueError):
        Time(*args)


@pytest.mark.parametrize("args", [(1.5,), ("1",), (True,)])
def test_non_integers_rejected(args):
    with pytest.raises(TypeError):
        Time(*args)


def test_incompatible_types_return_not_implemented():
    t = Time(1)
    assert t.__add__(60) is NotImplemented
    assert t.__sub__("1") is NotImplemented
    assert t.__eq__(3600) is NotImplemented
    assert t.__lt__(3600) is NotImplemented
    with pytest.raises(TypeError):
        t + 60


def test_repr():
    assert repr(Time(0, 75, 90)) == "Time(1, 16, 30)"
