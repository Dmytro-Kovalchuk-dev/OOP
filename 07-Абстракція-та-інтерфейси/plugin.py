"""Задача 7.9 (частина 1): абстракція Plugin і менеджер плагінів."""
import inspect
from abc import ABC, abstractmethod

from validators import require_text


class Plugin(ABC):
    """Плагін: ім'я (name) і перетворення даних (run)."""

    @property
    @abstractmethod
    def name(self):
        """Унікальне ім'я плагіна."""

    @abstractmethod
    def run(self, data):
        """Перетворити data й повернути результат."""


class PluginManager:
    """Реєструє класи плагінів і застосовує їх до даних по черзі."""

    def __init__(self):
        """Створити порожній менеджер."""
        self._plugins = []

    def register(self, cls):
        """Зареєструвати клас-плагін; повертає cls (можна як декоратор).

        Приймає лише неабстрактні підкласи Plugin (інакше TypeError);
        повторне ім'я плагіна — ValueError.
        """
        is_plugin = isinstance(cls, type) and issubclass(cls, Plugin)
        if not is_plugin or inspect.isabstract(cls):
            raise TypeError("register() приймає лише підкласи Plugin")
        plugin = cls()
        name = require_text(plugin.name, "name")
        if name in self.names():
            raise ValueError(f"плагін {name!r} уже зареєстровано")
        self._plugins.append(plugin)
        return cls

    def names(self):
        """Імена зареєстрованих плагінів у порядку реєстрації."""
        return [plugin.name for plugin in self._plugins]

    def run_all(self, data):
        """Застосувати плагіни по черзі; результат одного — вхід наступного."""
        for plugin in self._plugins:
            data = plugin.run(data)
        return data
