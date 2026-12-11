"""Задача 8.10: Playlist, Song; поверхневе й глибоке копіювання."""
from validators import require_text


class Song:
    """Пісня зі змінною назвою."""

    def __init__(self, title, artist):
        """Створити пісню."""
        self.title = title
        self._artist = require_text(artist, "artist")

    @property
    def title(self):
        """Назва пісні."""
        return self._title

    @title.setter
    def title(self, value):
        self._title = require_text(value, "title")

    @property
    def artist(self):
        """Виконавець."""
        return self._artist

    def copy(self):
        """Незалежна копія пісні."""
        return Song(self._title, self._artist)


class Playlist:
    """Список відтворення.

    Зв'язок: агрегація — пісні існують окремо й можуть бути в
    кількох списках. Тому копія може ділити пісні з оригіналом.
    """

    def __init__(self, name, songs=()):
        """Створити список; songs — початкові об'єкти Song."""
        self._name = require_text(name, "name")
        self._songs = []
        for song in songs:
            self.add(song)

    @property
    def name(self):
        """Назва списку."""
        return self._name

    def add(self, song):
        """Додати пісню."""
        if not isinstance(song, Song):
            raise TypeError("song має бути Song")
        self._songs.append(song)

    def songs(self):
        """Пісні (кортеж; самі об'єкти спільні з плейлистом)."""
        return tuple(self._songs)

    def shallow_copy(self):
        """Новий список з ТИМИ САМИМИ об'єктами Song."""
        return Playlist(self.name, self._songs)

    def deep_copy(self):
        """Новий список із незалежними копіями пісень."""
        return Playlist(self.name, [s.copy() for s in self._songs])
