import pytest

from email_address import Email


def test_user_and_domain():
    e = Email("ivan@example.com")
    assert (e.user, e.domain) == ("ivan", "example.com")
    assert e.address == "ivan@example.com"


def test_surrounding_spaces_are_removed():
    assert Email("  ivan@example.com ").address == "ivan@example.com"


def test_subdomains_and_dots_in_user_allowed():
    e = Email("o.k@univ.edu.ua")
    assert (e.user, e.domain) == ("o.k", "univ.edu.ua")


def test_minimal_valid_address():
    assert Email("a@b.c").domain == "b.c"


@pytest.mark.parametrize("address", [
    "plainaddress", "a@@b.com", "a@b@c.com", "@b.com", "a@",
    "a@b", "a@.com", "a@b.", "a@b..com", "a b@c.com", "a@b .com", "",
])
def test_invalid_addresses_rejected(address):
    with pytest.raises(ValueError):
        Email(address)


def test_setter_validates_and_updates_parts():
    e = Email("ivan@example.com")
    e.address = "petro@mail.ua"
    assert (e.user, e.domain) == ("petro", "mail.ua")


def test_rejected_setter_keeps_old_address():
    e = Email("ivan@example.com")
    with pytest.raises(ValueError):
        e.address = "broken"
    assert e.address == "ivan@example.com"


@pytest.mark.parametrize("name", ["user", "domain"])
def test_user_and_domain_are_read_only(name):
    with pytest.raises(AttributeError):
        setattr(Email("a@b.c"), name, "x")


def test_non_string_rejected():
    with pytest.raises(TypeError):
        Email(None)
    with pytest.raises(TypeError):
        Email(123)


def test_emails_are_independent():
    a, b = Email("a@b.c"), Email("a@b.c")
    a.address = "z@y.x"
    assert b.address == "a@b.c"
