import pytest

from plugin import Plugin, PluginManager
from sample_plugins import ExclaimPlugin, TrimPlugin, UpperPlugin


def named(plugin_name):
    """Створює клас-плагін із заданим ім'ям, що повертає дані як є."""
    class Custom(Plugin):
        @property
        def name(self):
            return plugin_name

        def run(self, data):
            return data

    return Custom


def test_run_all_applies_plugins_in_registration_order():
    first, second = PluginManager(), PluginManager()
    for cls in (TrimPlugin, UpperPlugin, ExclaimPlugin):
        first.register(cls)
    for cls in (ExclaimPlugin, TrimPlugin):
        second.register(cls)
    assert first.run_all("  привіт ") == "ПРИВІТ!"
    assert second.run_all(" a ") == "a !"


def test_run_all_without_plugins_returns_data_unchanged():
    assert PluginManager().run_all("текст") == "текст"
    assert PluginManager().run_all("") == ""


def test_plugins_validate_their_input():
    manager = PluginManager()
    manager.register(UpperPlugin)
    with pytest.raises(TypeError):
        manager.run_all(5)


def test_invalid_plugin_names_rejected():
    with pytest.raises(ValueError):
        PluginManager().register(named(""))
    with pytest.raises(TypeError):
        PluginManager().register(named(5))


def test_managers_are_independent():
    a, b = PluginManager(), PluginManager()
    a.register(UpperPlugin)
    assert b.names() == []
