import pytest

from items import Armor, Item, Potion, Weapon


def test_base_attributes_set_by_parent_constructor():
    for item in (Weapon(" Меч ", 3, 10), Potion(" Меч ", 3, 10),
                 Armor(" Меч ", 3, 10)):
        assert (item.name, item.weight) == ("Меч", 3)


def test_own_attributes():
    assert Weapon("Меч", 3, 12).damage == 12
    assert Potion("Зілля", 0.5, 30).healing == 30
    assert Armor("Щит", 8, 5).defense == 5


def test_describe_extends_base_description():
    assert Item("Камінь", 1).describe() == "Камінь (1 кг)"
    assert Weapon("Меч", 3, 12).describe() == "Меч (3 кг), шкода 12"
    assert Potion("Зілля", 0.5, 30).describe() == "Зілля (0.5 кг), лікує 30"
    assert Armor("Щит", 8, 5).describe() == "Щит (8 кг), захист 5"


def test_isinstance_checks():
    sword = Weapon("Меч", 3, 12)
    assert isinstance(sword, Weapon) and isinstance(sword, Item)
    assert not isinstance(sword, Potion)
    assert not isinstance(Item("Камінь", 1), Weapon)
    assert all(issubclass(c, Item) for c in (Weapon, Potion, Armor))


def test_tiny_positive_values_are_allowed_boundary():
    assert Weapon("Голка", 0.001, 0.1).damage == 0.1


@pytest.mark.parametrize("factory", [
    lambda: Item("", 1), lambda: Item("А", 0), lambda: Item("А", -1),
    lambda: Weapon("А", 1, 0), lambda: Potion("А", 1, -5),
    lambda: Armor("А", 1, 0),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


@pytest.mark.parametrize("factory", [
    lambda: Item(None, 1), lambda: Item("А", "1"),
    lambda: Weapon("А", 1, "10"), lambda: Armor("А", 1, None),
])
def test_wrong_types_rejected(factory):
    with pytest.raises(TypeError):
        factory()
