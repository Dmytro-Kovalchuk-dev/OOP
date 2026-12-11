import pytest

from validation import ValidationError, collect_errors, validate_user

GOOD = {"name": "Ія", "age": 20, "email": "ia@example.com"}


def test_valid_user_passes():
    validate_user(GOOD)
    assert collect_errors(GOOD) == []


def test_first_problem_is_raised():
    data = {"name": "", "age": 200, "email": "x"}
    with pytest.raises(ValidationError) as info:
        validate_user(data)
    assert info.value.field == "name"
    assert "порожнє" in info.value.message


def test_collect_errors_returns_all_problems():
    data = {"name": " ", "age": -1, "email": "no-at"}
    errors = collect_errors(data)
    assert [error.field for error in errors] == ["name", "age", "email"]


@pytest.mark.parametrize("age, ok", [(0, True), (150, True),
                                     (-1, False), (151, False)])
def test_age_boundaries(age, ok):
    assert (collect_errors({**GOOD, "age": age}) == []) is ok


@pytest.mark.parametrize("age", ["20", 20.5, None, True])
def test_age_must_be_integer(age):
    errors = collect_errors({**GOOD, "age": age})
    assert [error.field for error in errors] == ["age"]


def test_missing_fields_are_reported():
    assert len(collect_errors({})) == 3


def test_email_without_at_reported():
    with pytest.raises(ValidationError) as info:
        validate_user({**GOOD, "email": "ia.example.com"})
    assert info.value.field == "email"


@pytest.mark.parametrize("bad", [None, [], "user"])
def test_data_must_be_dict(bad):
    with pytest.raises(TypeError):
        collect_errors(bad)
