import pytest

from plugin import Plugin, PluginManager
from sample_plugins import TrimPlugin, UpperPlugin


def named(plugin_name):
    """Створює клас-плагін із заданим ім'ям, що повертає дані як є."""
    class Custom(Plugin):
        @property
        def name(self):
            return plugin_name

        def run(self, data):
            return data

    return Custom


def test_plugin_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Plugin()


def test_plugin_without_name_cannot_be_instantiated():
    class NoName(Plugin):
        def run(self, data):
            return data

    with pytest.raises(TypeError):
        NoName()


def test_register_accepts_subclasses_and_returns_the_class():
    manager = PluginManager()
    assert manager.register(UpperPlugin) is UpperPlugin
    manager.register(TrimPlugin)
    assert manager.names() == ["upper", "trim"]


def test_register_can_be_used_as_a_decorator():
    manager = PluginManager()

    @manager.register
    class Echo(Plugin):
        @property
        def name(self):
            return "echo"

        def run(self, data):
            return data

    assert manager.names() == ["echo"] and Echo().run(1) == 1


@pytest.mark.parametrize("bad", [
    str, int, "upper", UpperPlugin(), None, object, Plugin,
])
def test_register_rejects_everything_except_concrete_subclasses(bad):
    with pytest.raises(TypeError):
        PluginManager().register(bad)


def test_register_rejects_abstract_subclasses():
    class StillAbstract(Plugin):
        def run(self, data):
            return data

    with pytest.raises(TypeError):
        PluginManager().register(StillAbstract)


def test_duplicate_plugin_name_rejected():
    manager = PluginManager()
    manager.register(UpperPlugin)
    with pytest.raises(ValueError):
        manager.register(named("upper"))
    assert manager.names() == ["upper"]
