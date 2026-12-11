import pytest

from components import Attacker, Entity, Health, Mover
from entities import Orc, Rock, Tower, attack


def test_entities_have_expected_components():
    orc, tower, rock = Orc(), Tower(), Rock()
    assert all(orc.get(c) for c in (Health, Mover, Attacker))
    assert tower.get(Mover) is None and tower.get(Attacker)
    assert rock.get(Attacker) is None and rock.get(Mover) is None


def test_attack_reduces_target_health():
    orc, tower = Orc(), Tower()
    damage = attack(orc, tower)
    assert damage == orc.get(Attacker).damage
    assert tower.get(Health).hp == 300 - damage


def test_tower_can_attack_orc_until_dead():
    tower, orc = Tower(), Orc()
    for _ in range(3):
        attack(tower, orc)
    assert orc.get(Health).hp == 0 and not orc.get(Health).alive


def test_rock_cannot_attack():
    with pytest.raises(TypeError):
        attack(Rock(), Orc())


def test_attack_needs_target_with_health():
    bare = Entity("Привид", [Attacker(1)])
    with pytest.raises(TypeError):
        attack(Orc(), bare)


def test_damage_does_not_go_below_zero():
    health = Health(5)
    assert health.take_damage(100) == 5 and health.hp == 0


def test_entities_do_not_share_components():
    first, second = Orc(), Orc()
    attack(Tower(), first)
    assert second.get(Health).hp == 100


def test_mover_moves_by_speed():
    mover = Orc().get(Mover)
    mover.move(2)
    assert mover.position == 6


def test_invalid_components_rejected():
    with pytest.raises(TypeError):
        Entity("x", ["не компонент"])
    with pytest.raises(ValueError):
        Entity("x", [Health(1), Health(2)])
    with pytest.raises(ValueError):
        Health(0)


def test_state_cannot_be_assigned_from_outside():
    health = Orc().get(Health)
    with pytest.raises(AttributeError):
        health.hp = -50
