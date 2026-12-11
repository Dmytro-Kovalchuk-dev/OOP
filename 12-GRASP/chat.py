"""Задача 12.8 — GRASP: Indirection (ChatRoom між користувачами)."""
from validators import require_text


class ChatUser:
    """Учасник чату. Не знає інших учасників: говорить лише з кімнатою."""

    def __init__(self, name):
        """Створити користувача поза кімнатою."""
        self._name = require_text(name, "name")
        self._room = None
        self._inbox = []

    @property
    def inbox(self):
        """Отримані повідомлення (кортеж)."""
        return tuple(self._inbox)

    def say(self, text):
        """Сказати text у своїй кімнаті; поза кімнатою — RuntimeError."""
        if self._room is None:
            raise RuntimeError(f"{self._name} не в кімнаті")
        self._room.relay(self, require_text(text, "text"))

    def receive(self, sender_name, text):
        """Прийняти повідомлення від кімнати."""
        self._inbox.append(f"{sender_name}: {text}")

    def _set_room(self, room):
        self._room = room


class ChatRoom:
    """Indirection: посередник, через якого спілкуються користувачі,
    тому вони не пов'язані між собою напряму."""

    def __init__(self):
        """Створити порожню кімнату."""
        self._members = []

    def join(self, user):
        """Додати користувача (двічі — ValueError)."""
        if any(member is user for member in self._members):
            raise ValueError("користувач уже в кімнаті")
        self._members.append(user)
        user._set_room(self)

    def leave(self, user):
        """Вилучити користувача (якщо його немає — ValueError)."""
        if not any(member is user for member in self._members):
            raise ValueError("користувача немає в кімнаті")
        self._members = [m for m in self._members if m is not user]
        user._set_room(None)

    def relay(self, sender, text):
        """Розіслати повідомлення всім, крім відправника."""
        for member in self._members:
            if member is not sender:
                member.receive(sender._name, text)
