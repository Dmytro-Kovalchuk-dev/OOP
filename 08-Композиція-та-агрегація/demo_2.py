"""Демонстрація задач 8.6–8.10. Запуск: python demo_2.py"""
from entities import Orc, Rock, Tower, attack
from filesystem import Folder
from notifications import FakeTransport, Notifier
from playlist import Playlist, Song
from stack import Stack


def demo_stack():
    stack = Stack()
    stack.push(1)
    stack.push(2)
    print("8.6", stack.pop(), stack.size(), hasattr(stack, "append"))


def demo_notifier():
    transport = FakeTransport()
    Notifier(transport).notify("ann@example.com", "Привіт!")
    print("8.7", transport.sent)


def demo_entities():
    orc, tower = Orc(), Tower()
    print("8.8 орк б'є вежу:", attack(orc, tower))
    try:
        attack(Rock(), orc)
    except TypeError as error:
        print("8.8 помилка:", error)


def demo_filesystem():
    root = Folder("root")
    root.add_file("a.txt", 10)
    root.add_folder("docs").add_file("b.txt", 20)
    print("8.9", root.total_size(), root.count_files(), root.find("b.txt"))


def demo_playlist():
    original = Playlist("Мій", [Song("Щедрик", "Леонтович")])
    shallow, deep = original.shallow_copy(), original.deep_copy()
    shallow.songs()[0].title = "Змінено"
    print("8.10 оригінал:", original.songs()[0].title,
          "| глибока:", deep.songs()[0].title)


if __name__ == "__main__":
    for demo in (demo_stack, demo_notifier, demo_entities,
                 demo_filesystem, demo_playlist):
        demo()
