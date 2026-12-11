"""Задача 1.6: вимикач."""


class LightSwitch:
    """Вимикач, що спочатку вимкнений і рахує кількість перемикань."""

    def __init__(self):
        self._is_on = False
        self._switch_count = 0

    def toggle(self):
        """Перемкнути стан на протилежний."""
        self._is_on = not self._is_on
        self._switch_count += 1

    def is_on(self):
        """Чи увімкнено світло."""
        return self._is_on

    def switches(self):
        """Скільки разів вимикач перемикали."""
        return self._switch_count


if __name__ == "__main__":
    a, b, c = LightSwitch(), LightSwitch(), LightSwitch()
    a.toggle()
    b.toggle()
    b.toggle()
    for name, s in (("a", a), ("b", b), ("c", c)):
        print(name, s.is_on(), s.switches())
    # a True 1 / b False 2 / c False 0
