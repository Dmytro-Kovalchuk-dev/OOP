import pytest

from notifiers import (
    EmailNotifier, Notifier, PushNotifier, SmsNotifier, broadcast,
)


def test_each_notifier_formats_its_message():
    assert EmailNotifier().send("a@b.c", "Привіт") == "[email] a@b.c: Привіт"
    assert SmsNotifier().send("+380", "Привіт") == "[sms] +380: Привіт"
    assert PushNotifier().send("user1", "Привіт") == "[push] user1: Привіт"


@pytest.mark.parametrize("length, expected", [(19, 19), (20, 20), (21, 20)])
def test_sms_text_is_cut_to_20_characters(length, expected):
    message = SmsNotifier().send("+380", "x" * length)
    assert message == "[sms] +380: " + "x" * expected


def test_email_and_push_keep_long_text():
    long_text = "x" * 100
    assert EmailNotifier().send("a", long_text).endswith(long_text)
    assert PushNotifier().send("a", long_text).endswith(long_text)


def test_broadcast_returns_messages_in_order():
    channels = [EmailNotifier(), SmsNotifier(), PushNotifier()]
    result = broadcast(channels, "ivan", "Привіт")
    assert result == ["[email] ivan: Привіт", "[sms] ivan: Привіт",
                      "[push] ivan: Привіт"]


def test_broadcast_with_no_notifiers_is_empty():
    assert broadcast([], "ivan", "Привіт") == []


def test_broadcast_works_with_any_object_that_has_send():
    class Pager:
        def send(self, to, text):
            return f"pager {to} {text}"

    assert broadcast([Pager(), SmsNotifier()], "a", "b") == [
        "pager a b", "[sms] a: b"]


def test_isinstance_checks():
    for cls in (EmailNotifier, SmsNotifier, PushNotifier):
        assert isinstance(cls(), Notifier)
    assert not isinstance(EmailNotifier(), SmsNotifier)


def test_recipient_is_stripped():
    assert PushNotifier().send("  ivan ", "hi") == "[push] ivan: hi"


def test_base_notifier_is_abstract():
    with pytest.raises(NotImplementedError):
        Notifier().send("a", "b")


@pytest.mark.parametrize("to, text", [("", "hi"), ("a", ""), ("  ", "hi")])
def test_empty_arguments_rejected(to, text):
    with pytest.raises(ValueError):
        EmailNotifier().send(to, text)


@pytest.mark.parametrize("to, text", [(None, "hi"), ("a", 5)])
def test_wrong_types_rejected(to, text):
    with pytest.raises(TypeError):
        SmsNotifier().send(to, text)
