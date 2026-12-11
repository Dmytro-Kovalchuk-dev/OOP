import pytest

from person import Person


def test_name_is_stripped():
    assert Person("  Іван  ", 20).name == "Іван"


def test_name_setter_strips_and_validates():
    p = Person("Іван", 20)
    p.name = " Петро "
    assert p.name == "Петро"
    with pytest.raises(ValueError):
        p.name = "   "
    assert p.name == "Петро"


def test_empty_name_rejected():
    with pytest.raises(ValueError):
        Person("", 20)


@pytest.mark.parametrize("age", [0, 150])
def test_age_boundaries_allowed(age):
    assert Person("Іван", age).age == age


@pytest.mark.parametrize("age", [-1, 151])
def test_age_out_of_range_rejected(age):
    with pytest.raises(ValueError):
        Person("Іван", age)


def test_age_setter_rejects_and_keeps_old_value():
    p = Person("Іван", 20)
    with pytest.raises(ValueError):
        p.age = 200
    assert p.age == 20


@pytest.mark.parametrize("age", [17, 0])
def test_not_adult(age):
    assert not Person("Іван", age).is_adult


@pytest.mark.parametrize("age", [18, 150])
def test_adult(age):
    assert Person("Іван", age).is_adult


def test_is_adult_follows_age_changes():
    p = Person("Іван", 17)
    p.age = 18
    assert p.is_adult


def test_is_adult_is_read_only():
    with pytest.raises(AttributeError):
        Person("Іван", 20).is_adult = False


@pytest.mark.parametrize("age", ["20", 20.5, None, True])
def test_wrong_age_type_rejected(age):
    with pytest.raises(TypeError):
        Person("Іван", age)


def test_wrong_name_type_rejected():
    with pytest.raises(TypeError):
        Person(None, 20)
