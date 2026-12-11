"""Задача 6.7: медіа та черга відтворення."""
from validators import require_positive, require_text


class Media:
    """Медіа з назвою та тривалістю в секундах; play() — у нащадках."""

    def __init__(self, title, seconds):
        """Створити медіа; тривалість додатна."""
        self.title = require_text(title, "title").strip()
        self._seconds = require_positive(seconds, "seconds")

    def duration(self):
        """Тривалість у секундах."""
        return self._seconds

    def play(self):
        """Відтворити; реалізує нащадок."""
        raise NotImplementedError("play() має реалізувати нащадок")


class Song(Media):
    """Пісня з виконавцем."""

    def __init__(self, title, seconds, artist):
        """Створити пісню."""
        super().__init__(title, seconds)
        self.artist = require_text(artist, "artist").strip()

    def play(self):
        """Рядок про відтворення пісні."""
        return f"Грає пісня «{self.title}» ({self.artist})"


class Podcast(Media):
    """Подкаст із ведучим."""

    def __init__(self, title, seconds, host):
        """Створити подкаст."""
        super().__init__(title, seconds)
        self.host = require_text(host, "host").strip()

    def play(self):
        """Рядок про відтворення подкасту."""
        return f"Грає подкаст «{self.title}» від {self.host}"


class Video(Media):
    """Відео з роздільною здатністю."""

    def __init__(self, title, seconds, resolution="1080p"):
        """Створити відео."""
        super().__init__(title, seconds)
        self.resolution = require_text(resolution, "resolution").strip()

    def play(self):
        """Рядок про відтворення відео."""
        return f"Йде відео «{self.title}» у {self.resolution}"


class MediaQueue:
    """Черга медіа: загальна тривалість і відтворення по черзі."""

    def __init__(self):
        """Створити порожню чергу."""
        self._items = []

    def add(self, media):
        """Додати медіа (Media або нащадок), інакше TypeError."""
        if not isinstance(media, Media):
            raise TypeError("media має бути об'єктом Media")
        self._items.append(media)

    def total_duration(self):
        """Сумарна тривалість у секундах (порожня черга — 0)."""
        return sum(item.duration() for item in self._items)

    def play_all(self):
        """Відтворити все по черзі: список рядків."""
        return [item.play() for item in self._items]


if __name__ == "__main__":
    queue = MediaQueue()
    for item in (Song("Щедрик", 180, "Хор"), Podcast("Тех", 3600, "Олена"),
                 Video("Кіно", 5400)):
        queue.add(item)
    print(queue.total_duration())  # 9180
    print(*queue.play_all(), sep="\n")
