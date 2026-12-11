import pytest

from config import ConfigError, load_port


def test_valid_ports():
    assert load_port({"port": 8080}) == 8080
    assert load_port({"port": "443"}) == 443


@pytest.mark.parametrize("port", [1, 65535])
def test_boundaries_are_allowed(port):
    assert load_port({"port": port}) == port


@pytest.mark.parametrize("port", [0, 65536, -1])
def test_out_of_range_is_config_error(port):
    with pytest.raises(ConfigError) as info:
        load_port({"port": port})
    assert info.value.key == "port"


def test_missing_key_is_chained_from_key_error():
    with pytest.raises(ConfigError) as info:
        load_port({})
    assert isinstance(info.value.__cause__, KeyError)


def test_bad_text_is_chained_from_value_error():
    with pytest.raises(ConfigError) as info:
        load_port({"port": "abc"})
    assert isinstance(info.value.__cause__, ValueError)


@pytest.mark.parametrize("raw", [None, [80], 80.5, True])
def test_wrong_types_are_config_errors(raw):
    with pytest.raises(ConfigError) as info:
        load_port({"port": raw})
    assert isinstance(info.value.__cause__, TypeError)


def test_config_must_support_lookup():
    with pytest.raises(ConfigError):
        load_port(None)
