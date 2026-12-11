import pytest

from duck_typing import Duck, Person, Robot, chorus


def test_each_class_has_quote():
    assert Duck().quote() == "Кря-кря!"
    assert Robot("R2").quote() == "R2: БІП-БУП"
    assert Person("Іван", "Привіт").quote() == "Іван: «Привіт»"


def test_classes_have_no_common_parent_except_object():
    for cls in (Duck, Robot, Person):
        assert cls.__mro__ == (cls, object)


def test_chorus_collects_quotes_in_order():
    crowd = [Person("Іван", "Привіт"), Duck(), Robot("R2")]
    assert chorus(crowd) == ["Іван: «Привіт»", "Кря-кря!", "R2: БІП-БУП"]


def test_chorus_skips_objects_without_quote():
    class Stone:
        pass

    assert chorus([Duck(), Stone(), 42, "рядок", None, Duck()]) == [
        "Кря-кря!", "Кря-кря!"]


def test_chorus_skips_non_callable_quote_attribute():
    class Odd:
        quote = "це не метод"

    assert chorus([Odd(), Duck()]) == ["Кря-кря!"]


def test_chorus_boundaries():
    assert chorus([]) == []
    assert chorus([object(), object()]) == []


def test_any_new_class_with_quote_joins_the_chorus():
    class Parrot:
        def quote(self):
            return "Полллі хоче крекер"

    assert chorus([Parrot()]) == ["Полллі хоче крекер"]


def test_chorus_works_with_generators():
    assert chorus(obj for obj in (Duck(), Duck())) == ["Кря-кря!"] * 2


def test_empty_values_rejected():
    with pytest.raises(ValueError):
        Robot("")
    with pytest.raises(ValueError):
        Person("Іван", " ")
    with pytest.raises(ValueError):
        Person("", "Привіт")


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Robot(None)
    with pytest.raises(TypeError):
        Person("Іван", 5)
