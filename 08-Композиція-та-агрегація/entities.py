"""Задача 8.8 (частина 2): Orc, Tower, Rock і attack()."""
from components import Attacker, Entity, Health, Mover

ORC_HP, ORC_SPEED, ORC_DAMAGE = 100, 3, 15
TOWER_HP, TOWER_DAMAGE = 300, 40
ROCK_HP = 1000


class Orc(Entity):
    """Орк: Health + Mover + Attacker."""

    def __init__(self):
        super().__init__("Орк", [Health(ORC_HP), Mover(ORC_SPEED),
                                 Attacker(ORC_DAMAGE)])


class Tower(Entity):
    """Вежа: Health + Attacker (не рухається)."""

    def __init__(self):
        super().__init__("Вежа", [Health(TOWER_HP),
                                  Attacker(TOWER_DAMAGE)])


class Rock(Entity):
    """Скеля: лише Health."""

    def __init__(self):
        super().__init__("Скеля", [Health(ROCK_HP)])


def attack(attacker, target):
    """Атакує target; повертає завдану шкоду.

    TypeError, якщо в attacker немає Attacker або в target — Health.
    """
    weapon = attacker.get(Attacker)
    health = target.get(Health)
    if weapon is None:
        raise TypeError(f"{attacker.name} не вміє атакувати")
    if health is None:
        raise TypeError(f"{target.name} не має здоров'я")
    return health.take_damage(weapon.damage)
