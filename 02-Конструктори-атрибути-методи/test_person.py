import pytest

from person import Person


def test_full_name_and_initials():
    p = Person("Іван", "Коваль")
    assert p.full_name() == "Іван Коваль"
    assert p.initials() == "І.К."


def test_from_full_name():
    p = Person.from_full_name("Іван Коваль")
    assert (p.first_name, p.last_name) == ("Іван", "Коваль")


def test_from_full_name_handles_extra_spaces():
    p = Person.from_full_name("  Іван   Коваль ")
    assert p.full_name() == "Іван Коваль"


def test_initials_are_uppercase():
    assert Person("іван", "коваль").initials() == "І.К."


@pytest.mark.parametrize("text", ["Іван", "", "Іван Петрович Коваль"])
def test_from_full_name_rejects_wrong_format(text):
    with pytest.raises(ValueError):
        Person.from_full_name(text)


def test_empty_names_rejected():
    with pytest.raises(ValueError):
        Person("", "Коваль")
    with pytest.raises(ValueError):
        Person("Іван", "   ")


def test_non_string_rejected():
    with pytest.raises(TypeError):
        Person(None, "Коваль")
    with pytest.raises(TypeError):
        Person.from_full_name(42)


def test_objects_are_independent():
    a, b = Person("Іван", "Коваль"), Person("Іван", "Коваль")
    a.first_name = "Петро"
    assert b.full_name() == "Іван Коваль"
