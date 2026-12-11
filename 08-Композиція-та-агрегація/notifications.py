"""Задача 8.7: впровадження залежностей (Transport → Notifier)."""
import smtplib
from abc import ABC, abstractmethod
from email.message import EmailMessage

from validators import require_int, require_text

DEFAULT_PORT = 25


class Transport(ABC):
    """Інтерфейс каналу доставки повідомлень."""

    @abstractmethod
    def send(self, recipient, text):
        """Доставити text адресату recipient."""


class SmtpTransport(Transport):
    """Надсилає листи через SMTP-сервер."""

    def __init__(self, host, port=DEFAULT_PORT):
        """Запам'ятати адресу SMTP-сервера."""
        self._host = require_text(host, "host")
        self._port = require_int(port, "port")

    def send(self, recipient, text):
        """Надіслати лист на адресу recipient."""
        message = EmailMessage()
        message["To"] = require_text(recipient, "recipient")
        message.set_content(require_text(text, "text"))
        with smtplib.SMTP(self._host, self._port) as server:
            server.send_message(message)


class FakeTransport(Transport):
    """Запам'ятовує повідомлення замість відправлення (для тестів)."""

    def __init__(self):
        """Створити порожню «поштову скриньку»."""
        self._sent = []

    @property
    def sent(self):
        """Кортеж пар (адресат, текст)."""
        return tuple(self._sent)

    def send(self, recipient, text):
        """Зберегти повідомлення."""
        self._sent.append((require_text(recipient, "recipient"),
                           require_text(text, "text")))


class Notifier:
    """Сповіщувач. Канал доставки отримує ззовні (dependency injection)."""

    def __init__(self, transport):
        """Прийняти будь-яку реалізацію Transport."""
        if not isinstance(transport, Transport):
            raise TypeError("transport має бути Transport")
        self._transport = transport

    def notify(self, recipient, text):
        """Надіслати сповіщення через підключений канал."""
        self._transport.send(recipient, text)
