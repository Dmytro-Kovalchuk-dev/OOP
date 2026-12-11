import pytest

from password import Password

SECRET = "secret123"


def test_check_correct_and_wrong_password():
    p = Password(SECRET)
    assert p.check(SECRET)
    assert not p.check("secret124")
    assert not p.check("")


def test_set_replaces_password():
    p = Password(SECRET)
    p.set("anotherOne")
    assert not p.check(SECRET)
    assert p.check("anotherOne")


@pytest.mark.parametrize("length, valid", [(7, False), (8, True)])
def test_minimum_length_boundary(length, valid):
    candidate = "x" * length
    if valid:
        Password(candidate)
    else:
        with pytest.raises(ValueError):
            Password(candidate)


def test_short_password_in_set_keeps_old_one():
    p = Password(SECRET)
    with pytest.raises(ValueError):
        p.set("short")
    assert p.check(SECRET)


def test_password_is_not_stored_in_plain_text():
    p = Password(SECRET)
    assert not hasattr(p, "password")
    for value in vars(p).values():
        assert SECRET.encode() not in value
    assert SECRET not in repr(vars(p))


def test_same_password_gives_different_hashes():
    a, b = Password(SECRET), Password(SECRET)
    assert vars(a)["_hash"] != vars(b)["_hash"]
    assert a.check(SECRET) and b.check(SECRET)


def test_non_string_values_rejected():
    with pytest.raises(TypeError):
        Password(12345678)
    with pytest.raises(TypeError):
        Password(SECRET).check(12345678)


def test_empty_password_rejected():
    with pytest.raises(ValueError):
        Password("")
