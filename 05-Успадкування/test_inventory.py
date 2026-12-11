import pytest

from inventory import Inventory
from items import Armor, Item, Potion, Weapon


def filled():
    bag = Inventory()
    for item in (Weapon("Меч", 3, 12), Potion("Зілля", 0.5, 30),
                 Weapon("Сокира", 5, 15), Armor("Щит", 8, 5)):
        bag.add(item)
    return bag


def test_total_weight():
    assert filled().total_weight() == pytest.approx(16.5)


def test_empty_inventory_boundaries():
    bag = Inventory()
    assert bag.total_weight() == 0
    assert bag.of_type(Item) == []
    assert bag.strongest_weapon() is None


def test_of_type_uses_isinstance():
    bag = filled()
    assert [w.name for w in bag.of_type(Weapon)] == ["Меч", "Сокира"]
    assert [p.name for p in bag.of_type(Potion)] == ["Зілля"]
    assert [a.name for a in bag.of_type(Armor)] == ["Щит"]
    assert len(bag.of_type(Item)) == 4


def test_of_type_returns_empty_list_when_nothing_matches():
    bag = Inventory()
    bag.add(Potion("Зілля", 1, 1))
    assert bag.of_type(Weapon) == []


def test_strongest_weapon():
    assert filled().strongest_weapon().name == "Сокира"


def test_strongest_weapon_ignores_non_weapons_and_ties_pick_first():
    bag = Inventory()
    bag.add(Armor("Щит", 8, 999))
    assert bag.strongest_weapon() is None
    bag.add(Weapon("Перший", 1, 10))
    bag.add(Weapon("Другий", 1, 10))
    assert bag.strongest_weapon().name == "Перший"


def test_found_items_are_real_instances():
    for weapon in filled().of_type(Weapon):
        assert isinstance(weapon, Weapon) and isinstance(weapon, Item)
        assert not isinstance(weapon, Potion)


@pytest.mark.parametrize("thing", ["меч", 5, None, object()])
def test_add_rejects_non_items(thing):
    with pytest.raises(TypeError):
        Inventory().add(thing)


@pytest.mark.parametrize("cls", ["Weapon", 5, Weapon("А", 1, 1)])
def test_of_type_rejects_non_classes(cls):
    with pytest.raises(TypeError):
        filled().of_type(cls)


def test_inventories_are_independent():
    a, b = Inventory(), Inventory()
    a.add(Item("Камінь", 1))
    assert b.total_weight() == 0
