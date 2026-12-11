"""Задача 7.9 (частина 2): приклади плагінів для тексту."""
from plugin import Plugin, PluginManager


def _text(data):
    """Повернути data, якщо це рядок (порожній дозволений)."""
    if not isinstance(data, str):
        raise TypeError("плагін очікує рядок")
    return data


class TrimPlugin(Plugin):
    """Прибирає пробіли по краях."""

    @property
    def name(self):
        """Ім'я плагіна."""
        return "trim"

    def run(self, data):
        """Рядок без крайніх пробілів."""
        return _text(data).strip()


class UpperPlugin(Plugin):
    """Переводить текст у верхній регістр."""

    @property
    def name(self):
        """Ім'я плагіна."""
        return "upper"

    def run(self, data):
        """Рядок великими літерами."""
        return _text(data).upper()


class ExclaimPlugin(Plugin):
    """Додає знак оклику в кінці."""

    @property
    def name(self):
        """Ім'я плагіна."""
        return "exclaim"

    def run(self, data):
        """Рядок зі знаком оклику."""
        return _text(data) + "!"


if __name__ == "__main__":
    manager = PluginManager()
    for plugin_class in (TrimPlugin, UpperPlugin, ExclaimPlugin):
        manager.register(plugin_class)
    print(manager.names(), manager.run_all("  привіт "))
    # ['trim', 'upper', 'exclaim'] ПРИВІТ!
