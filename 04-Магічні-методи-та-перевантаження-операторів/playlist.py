"""Задача 4.7: плейлист пісень."""
from validators import require_text


class Playlist:
    """Іменований список пісень, що поводиться як колекція.

    Підтримує len(), індекси й зрізи, in, for, bool(), + та +=.
    """

    def __init__(self, name, songs=None):
        """Створити плейлист; назви пісень не можуть бути порожніми."""
        if isinstance(songs, str):
            raise TypeError("songs має бути колекцією назв, а не рядком")
        self._name = require_text(name, "name").strip()
        self._songs = [require_text(s, "song").strip() for s in songs or []]

    @property
    def name(self):
        """Назва плейлиста (лише читання)."""
        return self._name

    @property
    def songs(self):
        """Пісні як кортеж (змінити ззовні не можна)."""
        return tuple(self._songs)

    def __len__(self):
        """Кількість пісень; bool() спирається на неї (порожній — False)."""
        return len(self._songs)

    def __getitem__(self, key):
        """Пісня за індексом або новий Playlist для зрізу."""
        if isinstance(key, slice):
            return Playlist(self._name, self._songs[key])
        return self._songs[key]

    def __contains__(self, song):
        """Чи є пісня в плейлисті."""
        return song in self._songs

    def __iter__(self):
        """Обхід пісень у порядку додавання."""
        return iter(self._songs)

    def __add__(self, other):
        """Новий плейлист: пісні self, потім пісні other."""
        if not isinstance(other, Playlist):
            return NotImplemented
        name = f"{self._name} + {other._name}"
        return Playlist(name, self._songs + other._songs)

    def __iadd__(self, song):
        """playlist += "пісня" додає пісню в цей самий плейлист."""
        if not isinstance(song, str):
            return NotImplemented  # для Playlist спрацює __add__
        self._songs.append(require_text(song, "song").strip())
        return self

    def __str__(self):
        """Вигляд «назва (кількість)»."""
        return f"{self._name} ({len(self._songs)})"

    def __repr__(self):
        """Вигляд, з якого об'єкт можна відтворити."""
        return f"Playlist({self._name!r}, {self._songs!r})"


if __name__ == "__main__":
    a, b = Playlist("Рок", ["Song A", "Song B"]), Playlist("Поп", ["Song C"])
    c = a + b
    a += "Song D"
    print(c, a, len(a), "Song C" in c, bool(Playlist("Пусто")))
    print(a[0], a[1:3], list(c))  # Song A Рок (2) ['Song A', ...]
