import pytest

from config import Config


def test_get_returns_default_when_not_set():
    assert Config().get("theme") == "light"


def test_instance_value_overrides_default():
    c = Config({"theme": "dark"})
    assert c.get("theme") == "dark"


def test_set_changes_only_this_instance():
    a, b = Config(), Config()
    a.set("language", "en")
    assert a.get("language") == "en"
    assert b.get("language") == "uk"


def test_defaults_are_not_modified_by_instances():
    before = dict(Config.defaults)
    Config().set("theme", "dark")
    assert Config.defaults == before


def test_unknown_key_raises_key_error():
    with pytest.raises(KeyError):
        Config().get("missing")


def test_falsy_instance_value_is_not_replaced_by_default():
    assert Config({"font_size": 0}).get("font_size") == 0


def test_passed_dict_is_copied():
    source = {"theme": "dark"}
    c = Config(source)
    source["theme"] = "blue"
    assert c.get("theme") == "dark"
