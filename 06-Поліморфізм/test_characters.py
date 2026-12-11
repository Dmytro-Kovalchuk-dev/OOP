import pytest

from characters import Archer, Character, Mage, Warrior, battle


def test_warrior_always_hits_the_same():
    w = Warrior("Конан")
    assert [w.attack() for _ in range(3)] == [10, 10, 10]


def test_mage_spends_mana_and_then_hits_weakly():
    mage = Mage("Мерлін", 10)
    assert [mage.attack() for _ in range(3)] == [20, 20, 2]
    assert mage.mana == 0


def test_mage_mana_boundaries():
    exact = Mage("А", 5)
    assert exact.attack() == 20 and exact.mana == 0
    short = Mage("Б", 4)
    assert short.attack() == 2 and short.mana == 4
    assert Mage("В", 0).attack() == 2


def test_archer_miss_is_decided_by_the_dice():
    assert Archer("А", lambda: 0.1).attack() == 0
    assert Archer("А", lambda: 0.25).attack() == 12
    assert Archer("А", lambda: 0.99).attack() == 12


def test_archer_uses_random_by_default():
    archer = Archer("Робін")
    assert {archer.attack() for _ in range(200)} <= {0, 12}


def test_battle_with_one_warrior():
    assert battle([Warrior("А")], 10) == 1
    assert battle([Warrior("А")], 11) == 2
    assert battle([Warrior("А")], 100) == 10


def test_battle_with_mixed_team():
    team = [Warrior("А"), Archer("Б", lambda: 0.9)]
    assert battle(team, 22) == 1
    assert battle(team, 23) == 2


def test_battle_accounts_for_mage_running_out_of_mana():
    assert battle([Mage("М")], 60) == 3
    assert battle([Mage("М")], 62) == 4
    assert battle([Mage("М")], 63) == 5


def test_battle_with_zero_hp_needs_no_rounds():
    assert battle([Warrior("А")], 0) == 0


def test_battle_that_cannot_be_won_stops():
    blind = Archer("Сліпий", lambda: 0.0)
    with pytest.raises(RuntimeError):
        battle([blind], 10, max_rounds=5)


def test_battle_accepts_any_iterable_of_attackers():
    assert battle((m for m in [Warrior("А"), Warrior("Б")]), 20) == 1


def test_battle_invalid_arguments():
    with pytest.raises(ValueError):
        battle([], 10)
    with pytest.raises(ValueError):
        battle([Warrior("А")], -1)
    with pytest.raises(TypeError):
        battle([Warrior("А")], "10")


def test_isinstance_checks_and_abstract_base():
    for hero in (Warrior("А"), Mage("Б"), Archer("В")):
        assert isinstance(hero, Character)
    assert not isinstance(Warrior("А"), Mage)
    with pytest.raises(NotImplementedError):
        Character("Х").attack()


def test_mages_are_independent():
    a, b = Mage("А", 5), Mage("Б", 5)
    a.attack()
    assert (a.mana, b.mana) == (0, 5)


def test_invalid_construction_rejected():
    with pytest.raises(ValueError):
        Mage("М", -1)
    with pytest.raises(ValueError):
        Warrior("")
    with pytest.raises(TypeError):
        Archer("А", "кубик")
