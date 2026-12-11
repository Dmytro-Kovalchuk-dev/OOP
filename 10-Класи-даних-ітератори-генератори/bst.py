"""Задача 10.7: бінарне дерево пошуку BST."""


class _Node:
    """Вузол дерева."""

    __slots__ = ("value", "left", "right")

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def _walk(node):
    """Обхід зліва-направо (in-order) через yield from."""
    if node is not None:
        yield from _walk(node.left)
        yield node.value
        yield from _walk(node.right)


class BST:
    """Бінарне дерево пошуку без дублікатів.

    Обхід рекурсивний, тому для дуже вироджених дерев (глибина понад
    ~1000) Python може кинути RecursionError.
    """

    def __init__(self):
        """Створити порожнє дерево."""
        self._root = None
        self._size = 0

    def insert(self, value):
        """Додати значення; повторне ігнорується. True, якщо додано."""
        if self._root is None:
            self._root = _Node(value)
            self._size = 1
            return True
        node = self._root
        while value != node.value:
            side = "left" if value < node.value else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, _Node(value))
                self._size += 1
                return True
            node = child
        return False

    def __contains__(self, value):
        node = self._root
        while node is not None and value != node.value:
            node = node.left if value < node.value else node.right
        return node is not None

    def __len__(self):
        return self._size

    def __iter__(self):
        return _walk(self._root)

    def height(self):
        """Висота: 0 для порожнього дерева, 1 для одного вузла."""
        level, height = ([self._root] if self._root else []), 0
        while level:
            height += 1
            level = [child for node in level
                     for child in (node.left, node.right) if child]
        return height

    def min(self):
        """Найменше значення; ValueError, якщо дерево порожнє."""
        return self._extreme("left")

    def max(self):
        """Найбільше значення; ValueError, якщо дерево порожнє."""
        return self._extreme("right")

    def _extreme(self, side):
        if self._root is None:
            raise ValueError("дерево порожнє")
        node = self._root
        while getattr(node, side) is not None:
            node = getattr(node, side)
        return node.value
