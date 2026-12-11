import pytest

from stack import Stack


def test_push_pop_is_lifo():
    stack = Stack()
    for item in (1, 2, 3):
        stack.push(item)
    assert [stack.pop(), stack.pop(), stack.pop()] == [3, 2, 1]


def test_peek_does_not_remove():
    stack = Stack()
    stack.push("a")
    assert stack.peek() == "a" and stack.size() == 1


def test_size_changes_with_operations():
    stack = Stack()
    assert stack.size() == 0
    stack.push(1)
    stack.push(1)
    stack.pop()
    assert stack.size() == 1


def test_empty_stack_pop_and_peek_raise():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()


@pytest.mark.parametrize("method", ["append", "insert", "sort", "extend",
                                    "remove", "reverse", "clear"])
def test_list_methods_are_not_available(method):
    assert not hasattr(Stack(), method)


def test_stack_is_not_a_list_and_has_no_public_state():
    stack = Stack()
    assert not isinstance(stack, list)
    assert not [n for n in vars(stack) if not n.startswith("_")]


def test_stacks_are_independent():
    first, second = Stack(), Stack()
    first.push(1)
    assert second.size() == 0
