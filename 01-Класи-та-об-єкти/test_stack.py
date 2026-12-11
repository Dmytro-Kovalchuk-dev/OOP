import pytest

from stack import Stack


def test_push_pop_is_lifo():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.pop() == 2
    assert s.pop() == 1


def test_pop_and_peek_on_empty_return_none():
    s = Stack()
    assert s.pop() is None
    assert s.peek() is None


def test_peek_does_not_remove():
    s = Stack()
    s.push(7)
    assert s.peek() == 7
    assert s.size() == 1


def test_size_and_is_empty():
    s = Stack()
    assert s.is_empty()
    s.push(0)
    assert s.size() == 1
    assert not s.is_empty()


def test_stacks_are_independent():
    a, b = Stack(), Stack()
    a.push(1)
    assert b.is_empty()


@pytest.mark.parametrize("value", ["1", 1.5, None, True])
def test_push_rejects_non_integers(value):
    with pytest.raises(TypeError):
        Stack().push(value)
