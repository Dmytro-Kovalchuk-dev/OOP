import pytest

from date import Date


def test_from_string_creates_date():
    d = Date.from_string("2024-03-15")
    assert (d.year, d.month, d.day) == (2024, 3, 15)
    assert str(d) == "2024-03-15"


@pytest.mark.parametrize("year, expected", [
    (2024, True), (2023, False), (1900, False), (2000, True),
])
def test_is_leap(year, expected):
    assert Date.is_leap(year) is expected


@pytest.mark.parametrize("year, month, days", [
    (2024, 2, 29), (2023, 2, 28), (2024, 4, 30), (2024, 12, 31),
])
def test_days_in_month(year, month, days):
    assert Date(year, month, 1).days_in_month() == days


def test_last_day_of_month_is_allowed():
    assert Date(2024, 2, 29).day == 29


@pytest.mark.parametrize("args", [
    (2023, 2, 29), (2024, 13, 1), (2024, 0, 1), (2024, 1, 0), (0, 1, 1),
])
def test_invalid_dates_rejected(args):
    with pytest.raises(ValueError):
        Date(*args)


@pytest.mark.parametrize("text", [
    "2024/01/01", "2024-1-1", "abc", "2024-02-30", "",
])
def test_from_string_rejects_bad_text(text):
    with pytest.raises(ValueError):
        Date.from_string(text)


def test_non_integers_rejected():
    with pytest.raises(TypeError):
        Date("2024", 1, 1)
    with pytest.raises(TypeError):
        Date.from_string(20240101)


def test_dates_are_independent():
    a, b = Date(2024, 1, 1), Date(2024, 1, 1)
    a.day = 20
    assert b.day == 1
