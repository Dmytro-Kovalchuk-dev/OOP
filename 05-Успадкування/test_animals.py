import pytest

from animals import Animal, Cat, Cow, Dog


@pytest.mark.parametrize("animal, sound", [
    (Animal("Тварина"), "..."), (Dog("Рекс"), "Гав!"),
    (Cat("Мурка"), "Мяу!"), (Cow("Зорька"), "Му!"),
])
def test_speak_is_overridden(animal, sound):
    assert animal.speak() == sound


def test_intro_uses_speak_of_the_descendant():
    assert Cat("Мурка").intro() == "Я Мурка і кажу: Мяу!"
    assert Cow("Зорька").intro() == "Я Зорька і кажу: Му!"
    assert Animal("Х").intro() == "Я Х і кажу: ..."


def test_dog_extends_intro_through_super():
    dog = Dog("Рекс", "вівчарка")
    assert dog.intro() == "Я Рекс і кажу: Гав! Порода: вівчарка."


def test_isinstance_checks():
    dog = Dog("Рекс")
    assert isinstance(dog, Dog)
    assert isinstance(dog, Animal)
    assert not isinstance(dog, Cat)
    assert not isinstance(Animal("Х"), Dog)
    assert issubclass(Cow, Animal)


def test_parent_constructor_is_called_via_super():
    for animal in (Dog("  Рекс "), Cat(" Мурка"), Cow("Зорька ")):
        assert animal.name == animal.name.strip()
        assert animal.name
    assert Dog(" Рекс ").name == "Рекс"


def test_own_attributes_and_defaults():
    assert Dog("Рекс").breed == "дворняга"
    assert Cat("Мурка").color == "сірий"
    assert Cow("Зорька").milk_per_day == 0
    assert Cow("Зорька", 18.5).milk_per_day == 18.5


def test_polymorphism_over_a_list():
    herd = [Dog("А"), Cat("Б"), Cow("В")]
    assert [a.speak() for a in herd] == ["Гав!", "Мяу!", "Му!"]


@pytest.mark.parametrize("factory", [Animal, Dog, Cat, Cow])
def test_empty_name_rejected(factory):
    with pytest.raises(ValueError):
        factory("  ")


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Dog(None)
    with pytest.raises(TypeError):
        Cow("Зорька", "багато")


def test_invalid_own_attributes_rejected():
    with pytest.raises(ValueError):
        Cow("Зорька", -1)
    with pytest.raises(ValueError):
        Dog("Рекс", "")
