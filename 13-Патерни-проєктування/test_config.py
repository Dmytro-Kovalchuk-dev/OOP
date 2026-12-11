import pytest

from config import AppConfig


@pytest.fixture(autouse=True)
def clean():
    AppConfig().reset()
    yield
    AppConfig().reset()


def test_two_instances_are_one_object():
    assert AppConfig() is AppConfig()


def test_values_are_shared_between_instances():
    AppConfig().set("debug", True)
    assert AppConfig().get("debug") is True


def test_get_default_and_missing():
    assert AppConfig().get("x") is None and AppConfig().get("x", 5) == 5


def test_reset_clears_values_but_keeps_instance():
    first = AppConfig()
    first.set("a", 1)
    first.reset()
    assert AppConfig().get("a") is None and AppConfig() is first


def test_invalid_key():
    with pytest.raises(ValueError):
        AppConfig().set("", 1)
    with pytest.raises(TypeError):
        AppConfig().set(5, 1)


def test_new_client_uses_config_without_changing_it():
    class FeatureFlag:
        def enabled(self):
            return AppConfig().get("feature", False)

    AppConfig().set("feature", True)
    assert FeatureFlag().enabled() is True
