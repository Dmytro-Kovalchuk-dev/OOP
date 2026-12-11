import pytest

from tools import Calendar, Stats, TextTools


def test_stats():
    assert Stats.mean([1, 2, 3, 4]) == 2.5
    assert Stats.median([3, 1, 2]) == 2 and Stats.median([4, 1, 3, 2]) == 2.5
    assert Stats.mean([7]) == 7 == Stats.median([7])


def test_stats_reject_bad_input():
    for method in (Stats.mean, Stats.median):
        with pytest.raises(ValueError):
            method([])
        with pytest.raises(TypeError):
            method([1, "2"])


def test_text_tools():
    assert TextTools.slugify("  Привіт, Світе! 2024 ") == "привіт-світе-2024"
    assert TextTools.slugify("") == "" and TextTools.slugify("!!!") == ""
    assert TextTools.word_count("а  б\tв\nг") == 4
    assert TextTools.word_count("") == 0


@pytest.mark.parametrize("year, leap", [(2024, True), (1900, False),
                                        (2000, True), (2023, False)])
def test_is_leap(year, leap):
    assert Calendar.is_leap(year) is leap


def test_days_in_month():
    assert Calendar.days_in_month(2024, 2) == 29
    assert Calendar.days_in_month(2023, 2) == 28
    assert Calendar.days_in_month(2023, 12) == 31
    assert Calendar.days_in_month(2023, 4) == 30
    for month in (0, 13):
        with pytest.raises(ValueError):
            Calendar.days_in_month(2023, month)


def test_each_class_is_described_by_one_sentence_without_and():
    for cls in (Stats, TextTools, Calendar):
        doc = cls.__doc__
        assert doc.count(".") == 1 and " і " not in f" {doc} "
