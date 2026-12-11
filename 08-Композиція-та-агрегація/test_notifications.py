import smtplib

import pytest

from notifications import FakeTransport, Notifier, SmtpTransport, Transport


def test_notification_reaches_fake_transport():
    transport = FakeTransport()
    Notifier(transport).notify("ann@example.com", "Привіт")
    assert transport.sent == (("ann@example.com", "Привіт"),)


def test_messages_keep_their_order():
    transport = FakeTransport()
    notifier = Notifier(transport)
    notifier.notify("a", "1")
    notifier.notify("b", "2")
    assert [text for _, text in transport.sent] == ["1", "2"]


def test_transport_is_an_abstract_interface():
    with pytest.raises(TypeError):
        Transport()


def test_notifier_requires_a_transport():
    for bad in (None, "smtp", object()):
        with pytest.raises(TypeError):
            Notifier(bad)


@pytest.mark.parametrize("recipient, text", [("", "x"), ("a", " ")])
def test_empty_data_rejected_and_nothing_stored(recipient, text):
    transport = FakeTransport()
    with pytest.raises(ValueError):
        Notifier(transport).notify(recipient, text)
    assert transport.sent == ()


def test_smtp_transport_sends_through_server(monkeypatch):
    sent = []

    class FakeServer:
        def __init__(self, host, port):
            sent.append((host, port))

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def send_message(self, message):
            sent.append((message["To"], message.get_content().strip()))

    monkeypatch.setattr(smtplib, "SMTP", FakeServer)
    Notifier(SmtpTransport("mail.local", 2525)).notify("a@b.c", "Hi")
    assert sent == [("mail.local", 2525), ("a@b.c", "Hi")]


def test_smtp_transport_validates_settings():
    with pytest.raises(ValueError):
        SmtpTransport("")
    with pytest.raises(TypeError):
        SmtpTransport("host", "25")
