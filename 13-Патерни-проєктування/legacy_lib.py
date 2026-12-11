"""Імітація сторонньої бібліотеки (її код змінювати не можна)."""


class LegacySensor:
    """Старий датчик, що віддає градуси Фаренгейта."""

    def __init__(self, fahrenheit):
        self._fahrenheit = fahrenheit

    def read_fahrenheit(self):
        return self._fahrenheit


class OldLogger:
    """Старий логер із власним інтерфейсом write_line."""

    def __init__(self):
        self.lines = []

    def write_line(self, level, text):
        self.lines.append(f"[{level}] {text}")
