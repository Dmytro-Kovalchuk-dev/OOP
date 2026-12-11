"""Задача 3.4: пароль, що зберігається лише у вигляді хеша."""
import hashlib
import hmac
import os

from validators import require_text

MIN_LENGTH = 8
SALT_BYTES = 16
ITERATIONS = 100_000


def _derive(password, salt):
    """Хеш пароля PBKDF2-HMAC-SHA256 із заданою сіллю."""
    data = password.encode("utf-8")
    return hashlib.pbkdf2_hmac("sha256", data, salt, ITERATIONS)


class Password:
    """Пароль, від якого зберігаються лише сіль і хеш.

    Прочитати пароль із об'єкта неможливо: його можна лише
    перевірити методом check.
    """

    def __init__(self, password):
        """Створити об'єкт із початковим паролем (мін. 8 символів)."""
        self._salt = b""
        self._hash = b""
        self.set(password)

    def set(self, new):
        """Замінити пароль; коротший за 8 символів — ValueError."""
        if len(require_text(new, "new")) < MIN_LENGTH:
            raise ValueError(f"пароль має містити від {MIN_LENGTH} символів")
        self._salt = os.urandom(SALT_BYTES)
        self._hash = _derive(new, self._salt)

    def check(self, candidate):
        """Чи збігається candidate з поточним паролем."""
        if not isinstance(candidate, str):
            raise TypeError("candidate має бути рядком")
        guess = _derive(candidate, self._salt)
        return hmac.compare_digest(guess, self._hash)


if __name__ == "__main__":
    a, b = Password("secret123"), Password("secret123")
    print(a.check("secret123"), a.check("wrong"))  # True False
    a.set("newPassword")
    print(a.check("secret123"), a.check("newPassword"))  # False True
    print(vars(b).keys())  # лише _salt і _hash, самого пароля немає
