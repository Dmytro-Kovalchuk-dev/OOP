import pytest

from registration import (EmailRule, NameRule, PasswordRule, User,
                          ValidationError, Validator)
from registration_service import (FakeNotifier, InMemoryUserRepository,
                                  RegistrationService, UniqueEmailRule)

GOOD = User("Ія", "ia@example.com", "password1")


def make(extra=()):
    repo, notifier = InMemoryUserRepository(), FakeNotifier()
    rules = [NameRule(), EmailRule(), PasswordRule(),
             UniqueEmailRule(repo), *extra]
    return RegistrationService(rules, repo, notifier), repo, notifier


def test_successful_registration_saves_and_notifies():
    service, repo, notifier = make()
    service.register(GOOD)
    assert repo.users == {GOOD.email: GOOD}
    assert notifier.sent == [(GOOD.email, "Вітаємо, Ія!")]


@pytest.mark.parametrize("user, rule", [
    (User(" ", "a@b", "password1"), "name"),
    (User("Ія", "no-at", "password1"), "email"),
    (User("Ія", "a@b", "short"), "password")])
def test_rule_failure_stops_registration(user, rule):
    service, repo, notifier = make()
    with pytest.raises(ValidationError) as info:
        service.register(user)
    assert info.value.rule == rule
    assert repo.users == {} and notifier.sent == []


def test_duplicate_email_rejected():
    service, repo, notifier = make()
    service.register(GOOD)
    with pytest.raises(ValidationError):
        service.register(GOOD)
    assert len(notifier.sent) == 1 and len(repo.users) == 1


def test_new_rule_added_without_changing_service():
    class NoSpacesInName(Validator):
        def validate(self, user):
            if " " in user.name:
                raise ValidationError("name", "без пробілів")

    service, repo, _ = make([NoSpacesInName()])
    with pytest.raises(ValidationError):
        service.register(User("Ія Ія", "a@b", "password1"))
    service.register(GOOD)
    assert GOOD.email in repo.users


def test_password_boundary():
    service, _, _ = make()
    service.register(User("Ія", "a@b", "12345678"))
    with pytest.raises(ValidationError):
        service.register(User("Ія", "c@d", "1234567"))


def test_no_rules_means_everything_passes():
    repo, notifier = InMemoryUserRepository(), FakeNotifier()
    RegistrationService([], repo, notifier).register(User("", "", ""))
    assert len(repo.users) == 1


def test_validator_is_abstract():
    with pytest.raises(TypeError):
        Validator()
