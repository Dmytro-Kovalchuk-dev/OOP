import pytest

from dispatch import Calculator, describe


@pytest.mark.parametrize("value, text", [
    (5, "ціле число 5"),
    (2.5, "дробове число 2.5"),
    ("hi", "рядок довжини 2: 'hi'"),
    ([1, 2, 3], "список, елементів: 3"),
    ({"a": 1}, "словник, ключів: 1"),
    (True, "логічне значення True"),
    (None, "об'єкт типу NoneType"),
    ((1, 2), "об'єкт типу tuple"),
])
def test_describe_by_type(value, text):
    assert describe(value) == text


def test_describe_boundaries():
    assert describe(0) == "ціле число 0"
    assert describe("") == "рядок довжини 0: ''"
    assert describe([]) == "список, елементів: 0"
    assert describe({}) == "словник, ключів: 0"


def test_describe_handles_subclasses_of_registered_types():
    class MyInt(int):
        pass

    assert describe(MyInt(7)) == "ціле число 7"


def test_describe_registry_has_all_required_types():
    for cls in (int, float, str, list, dict, object):
        assert cls in describe.registry


def test_calculator_adds_numbers():
    calc = Calculator()
    assert calc.add(1, 2, 3) == 6
    assert calc.add(1.5, 2) == pytest.approx(3.5)
    assert calc.add(5) == 5
    assert calc.add(-1, 1) == 0


def test_calculator_concatenates_strings():
    calc = Calculator()
    assert calc.add("a", "b", "c") == "abc"
    assert calc.add("solo") == "solo"
    assert calc.add("", "x") == "x"


def test_calculator_rejects_mixed_types():
    with pytest.raises(TypeError):
        Calculator().add(1, "a")
    with pytest.raises(TypeError):
        Calculator().add("a", 1)


@pytest.mark.parametrize("bad", [[1], (1,), None, {"a": 1}, True])
def test_calculator_rejects_unsupported_types(bad):
    with pytest.raises(TypeError):
        Calculator().add(bad, bad)
    with pytest.raises(TypeError):
        Calculator().add(bad)


def test_calculator_requires_arguments():
    with pytest.raises(ValueError):
        Calculator().add()
