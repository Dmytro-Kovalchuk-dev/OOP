import pytest

from generic import Score
from typed_list import TypedList


def test_append_accepts_only_the_given_type():
    numbers = TypedList(int)
    numbers.append(1)
    numbers.append(2)
    assert list(numbers) == [1, 2]
    with pytest.raises(TypeError):
        numbers.append("3")
    assert len(numbers) == 2


def test_different_item_types():
    words = TypedList(str, ["a", "b"])
    assert words[1] == "b"
    with pytest.raises(TypeError):
        words.append(5)
    scores = TypedList(Score)
    scores.append(Score(1))
    with pytest.raises(TypeError):
        scores.append(1)


def test_initial_items_are_checked():
    assert len(TypedList(int, [1, 2, 3])) == 3
    with pytest.raises(TypeError):
        TypedList(int, [1, "2"])


def test_extend_is_all_or_nothing():
    numbers = TypedList(int, [1])
    with pytest.raises(TypeError):
        numbers.extend([2, 3, "x"])
    assert list(numbers) == [1]
    numbers.extend(range(2, 4))
    assert list(numbers) == [1, 2, 3]


def test_container_protocol():
    numbers = TypedList(int, [10, 20, 30])
    assert len(numbers) == 3
    assert numbers[0] == 10 and numbers[-1] == 30
    assert numbers[1:] == [20, 30]
    assert [n * 2 for n in numbers] == [20, 40, 60]
    with pytest.raises(IndexError):
        numbers[3]


def test_empty_list_boundary():
    numbers = TypedList(int)
    assert len(numbers) == 0
    assert list(numbers) == []
    assert numbers.item_type is int


def test_subclasses_of_the_type_are_accepted():
    class MyInt(int):
        pass

    numbers = TypedList(int, [MyInt(1), True])
    assert len(numbers) == 2


def test_repr():
    assert repr(TypedList(int, [1, 2])) == "TypedList(int, [1, 2])"


def test_lists_are_independent():
    a, b = TypedList(int), TypedList(int)
    a.append(1)
    assert len(b) == 0


def test_item_type_must_be_a_class():
    with pytest.raises(TypeError):
        TypedList("int")
    with pytest.raises(TypeError):
        TypedList(None)


def test_initial_iterable_is_copied():
    source = [1, 2]
    numbers = TypedList(int, source)
    source.append(3)
    assert list(numbers) == [1, 2]
