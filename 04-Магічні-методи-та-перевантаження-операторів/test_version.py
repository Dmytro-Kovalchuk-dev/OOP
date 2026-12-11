import pytest

from version import Version


def test_numeric_comparison_not_text():
    assert Version("1.2.10") > Version("1.2.9")
    assert Version("1.10") > Version("1.9")
    assert Version("2.0") > Version("1.99.99")


def test_all_comparison_operators():
    low, high = Version("1.2"), Version("1.3")
    assert low < high and low <= high
    assert high > low and high >= low
    assert low != high
    assert low <= Version("1.2") and low >= Version("1.2")


def test_sorted_list_of_versions():
    versions = [Version(t) for t in ("1.10", "1.2", "1.9", "1.2.1")]
    ordered = [str(v) for v in sorted(versions)]
    assert ordered == ["1.2", "1.2.1", "1.9", "1.10"]


def test_trailing_zeros_do_not_matter():
    assert Version("1.0") == Version("1.0.0")
    assert Version("1") == Version("1.0")
    assert Version("1.0") < Version("1.0.1")


def test_hash_matches_equality():
    assert hash(Version("1.0")) == hash(Version("1.0.0"))
    assert len({Version("1.0"), Version("1.0.0"), Version("2")}) == 2


def test_str_repr_and_components():
    v = Version(" 1.2.10 ")
    assert str(v) == "1.2.10"
    assert repr(v) == "Version('1.2.10')"
    assert v.components == (1, 2, 10)


def test_single_component_and_zero_version():
    assert Version("7").components == (7,)
    assert Version("0") < Version("0.0.1")


@pytest.mark.parametrize("text", [
    "", "  ", "1..2", "1.2.", ".1", "a.b", "v1.2", "1.2-beta", "1,2", "-1",
])
def test_invalid_format_rejected(text):
    with pytest.raises(ValueError):
        Version(text)


@pytest.mark.parametrize("value", [1.2, 1, None])
def test_non_string_rejected(value):
    with pytest.raises(TypeError):
        Version(value)


def test_incompatible_types_return_not_implemented():
    v = Version("1.2")
    assert v.__eq__("1.2") is NotImplemented
    assert v.__lt__("1.3") is NotImplemented
    assert v != "1.2"
    with pytest.raises(TypeError):
        v < "1.3"
