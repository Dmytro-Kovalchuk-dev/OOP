import pytest

from generic import Score, largest


def test_largest_of_numbers_and_strings():
    assert largest([3, 9, 4]) == 9
    assert largest([-5, -2, -9]) == -2
    assert largest([1.5, 2, 0.5]) == 2
    assert largest(["kiwi", "apple", "plum"]) == "plum"


def test_largest_with_key():
    words = ["kiwi", "apple", "plum"]
    assert largest(words, key=len) == "apple"
    assert largest([3, -9, 4], key=abs) == -9


def test_largest_of_custom_class_with_only_lt():
    top = largest([Score(5), Score(12), Score(7)])
    assert top.points == 12
    assert largest([Score(5), Score(1)], key=lambda s: -s.points).points == 1


def test_largest_picks_first_of_equal_items():
    first, second = Score(10), Score(10)
    assert largest([first, second]) is first
    assert largest(["bb", "aa"], key=len) == "bb"


def test_largest_works_with_any_iterable():
    assert largest((1, 5, 2)) == 5
    assert largest(x * 2 for x in range(4)) == 6
    assert largest({3, 8}) == 8


def test_single_element_boundary():
    assert largest([42]) == 42


def test_empty_collection_rejected():
    with pytest.raises(ValueError):
        largest([])
    with pytest.raises(ValueError):
        largest(iter(()))


def test_incomparable_items_rejected():
    with pytest.raises(TypeError):
        largest([1, "a"])
    with pytest.raises(TypeError):
        largest([Score(1), 5])


def test_non_callable_key_rejected():
    with pytest.raises(TypeError):
        largest([1, 2], key="len")


def test_score_validation_and_repr():
    assert repr(Score(3)) == "Score(3)"
    assert Score(1) < Score(2)
    assert Score(1).__lt__(5) is NotImplemented
    with pytest.raises(TypeError):
        Score("5")
    with pytest.raises(ValueError):
        Score(float("nan"))
