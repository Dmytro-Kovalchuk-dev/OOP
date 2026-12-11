import pytest

from result import Result, parse_int, safe_div


def test_ok_result():
    result = Result.ok(5)
    assert result.is_ok() and result.unwrap() == 5
    assert result.unwrap_or(0) == 5


def test_err_result_unwrap_raises_stored_error():
    error = ValueError("погано")
    result = Result.err(error)
    assert not result.is_ok()
    with pytest.raises(ValueError) as info:
        result.unwrap()
    assert info.value is error
    assert result.unwrap_or(7) == 7


def test_map_transforms_ok_and_skips_err():
    assert Result.ok(2).map(lambda x: x * 10).unwrap() == 20
    err = Result.err(KeyError("k"))
    assert err.map(lambda x: x * 10) is err


def test_map_chain():
    assert parse_int("4").map(lambda x: x + 1).map(str).unwrap() == "5"


def test_safe_div():
    assert safe_div(10, 4).unwrap() == 2.5
    assert safe_div(0, 5).unwrap() == 0
    result = safe_div(1, 0)
    assert not result.is_ok()
    with pytest.raises(ZeroDivisionError):
        result.unwrap()


def test_safe_div_with_wrong_types():
    assert not safe_div("1", 2).is_ok()


@pytest.mark.parametrize("text, value", [("42", 42), (" -7 ", -7),
                                         ("0", 0)])
def test_parse_int_ok(text, value):
    assert parse_int(text).unwrap() == value


@pytest.mark.parametrize("text", ["", "abc", "1.5", None])
def test_parse_int_err(text):
    result = parse_int(text)
    assert not result.is_ok() and result.unwrap_or(-1) == -1


def test_err_requires_exception_and_repr():
    with pytest.raises(TypeError):
        Result.err("текст")
    assert repr(Result.ok(1)) == "Result.ok(1)"
    assert repr(Result.err(ValueError("x"))).startswith("Result.err(")
