"""Задача 3.10: електронна адреса з валідацією."""
from validators import require_text

SEPARATOR = "@"


def _validated(address):
    """Повернути адресу без пробілів по краях або кинути ValueError."""
    text = require_text(address, "address").strip()
    user, separator, domain = text.partition(SEPARATOR)
    labels = domain.split(".")
    is_valid = (
        separator == SEPARATOR and user and SEPARATOR not in domain
        and len(labels) >= 2 and all(labels)
        and not any(char.isspace() for char in text)
    )
    if not is_valid:
        raise ValueError(f"некоректна адреса: {address!r}")
    return text


class Email:
    """Електронна адреса виду user@domain.tld.

    Адреса перевіряється під час кожної зміни; user і domain — лише
    для читання й обчислюються з адреси.
    """

    def __init__(self, address):
        """Створити адресу; некоректна дає ValueError."""
        self.address = address

    @property
    def address(self):
        """Повна адреса."""
        return self._address

    @address.setter
    def address(self, value):
        self._address = _validated(value)

    @property
    def user(self):
        """Частина до @ (лише читання)."""
        return self._address.partition(SEPARATOR)[0]

    @property
    def domain(self):
        """Частина після @ (лише читання)."""
        return self._address.partition(SEPARATOR)[2]


if __name__ == "__main__":
    a, b = Email(" ivan@example.com "), Email("olena@mail.ua")
    print(a.address, a.user, a.domain)  # ivan@example.com ivan example.com
    b.address = "o.k@univ.edu.ua"
    print(b.user, b.domain, a.domain)  # o.k univ.edu.ua example.com
