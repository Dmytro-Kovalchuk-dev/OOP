"""Задача 6.10: персонажі гри та функція battle()."""
import random

from validators import require_non_negative, require_text

WARRIOR_DAMAGE = 10
SPELL_DAMAGE = 20
SPELL_COST = 5
STAFF_DAMAGE = 2
DEFAULT_MANA = 15
ARROW_DAMAGE = 12
MISS_CHANCE = 0.25
MAX_ROUNDS = 1000


class Character:
    """Персонаж; attack() повертає шкоду за один хід."""

    def __init__(self, name):
        """Створити персонажа з непорожнім ім'ям."""
        self.name = require_text(name, "name").strip()

    def attack(self):
        """Шкода за хід; реалізує нащадок."""
        raise NotImplementedError("attack() має реалізувати нащадок")


class Warrior(Character):
    """Воїн: завжди б'є з однаковою силою."""

    def attack(self):
        """Стабільна шкода мечем."""
        return WARRIOR_DAMAGE


class Mage(Character):
    """Маг: заклинання коштує ману; без мани б'є слабо."""

    def __init__(self, name, mana=DEFAULT_MANA):
        """Створити мага із запасом мани (>= 0)."""
        super().__init__(name)
        self._mana = require_non_negative(mana, "mana")

    @property
    def mana(self):
        """Залишок мани."""
        return self._mana

    def attack(self):
        """Заклинання (мана зменшується) або слабкий удар без мани."""
        if self._mana < SPELL_COST:
            return STAFF_DAMAGE
        self._mana -= SPELL_COST
        return SPELL_DAMAGE


class Archer(Character):
    """Лучник: промах визначає функція-«кубик» (число 0..1)."""

    def __init__(self, name, dice=None):
        """Створити лучника; dice за замовчуванням — random.random."""
        super().__init__(name)
        if dice is not None and not callable(dice):
            raise TypeError("dice має бути функцією без аргументів")
        self._dice = dice or random.random

    def attack(self):
        """Шкода стрілою або 0 при промаху (кидок < 0.25)."""
        return ARROW_DAMAGE if self._dice() >= MISS_CHANCE else 0


def battle(team, hp, max_rounds=MAX_ROUNDS):
    """Скільки раундів потрібно команді, щоб знищити ворога з hp.

    У кожному раунді б'ють усі. Якщо за max_rounds не вдалося — RuntimeError.
    """
    members = list(team)
    if not members:
        raise ValueError("команда порожня")
    remaining, rounds = require_non_negative(hp, "hp"), 0
    while remaining > 0:
        if rounds >= max_rounds:
            raise RuntimeError(f"ворога не знищено за {max_rounds} раундів")
        remaining -= sum(member.attack() for member in members)
        rounds += 1
    return rounds


if __name__ == "__main__":
    squad = [Warrior("Конан"), Mage("Мерлін"), Archer("Робін", lambda: 0.9)]
    print(battle(squad, 100))  # 3 (по 42 за раунд)
