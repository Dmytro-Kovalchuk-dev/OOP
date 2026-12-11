"""Задача 8.9 (частина 2): Folder (рекурсивна композиція)."""
from fs_nodes import File, Node


class Folder(Node):
    """Папка, що містить файли та інші папки.

    Зв'язок: композиція. Дочірні вузли створює сама папка
    (add_file, add_folder); вони не існують поза нею.
    """

    def __init__(self, name):
        """Створити порожню папку."""
        super().__init__(name)
        self._children = []

    def children(self):
        """Вміст папки (кортеж, лише для читання)."""
        return tuple(self._children)

    def _ensure_free(self, name):
        if any(child.name == name for child in self._children):
            raise ValueError(f"«{name}» уже існує")

    def add_file(self, name, size):
        """Створити файл усередині папки й повернути його."""
        self._ensure_free(name)
        self._children.append(File(name, size))
        return self._children[-1]

    def add_folder(self, name):
        """Створити вкладену папку й повернути її."""
        self._ensure_free(name)
        self._children.append(Folder(name))
        return self._children[-1]

    def total_size(self):
        return sum(child.total_size() for child in self._children)

    def count_files(self):
        return sum(child.count_files() for child in self._children)

    def _find(self, name, parent_path):
        path = self._path(parent_path)
        if name == self.name:
            return path
        for child in self._children:
            found = child._find(name, path)
            if found:
                return found
        return None
