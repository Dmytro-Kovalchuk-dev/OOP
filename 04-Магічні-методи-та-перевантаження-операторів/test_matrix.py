import pytest

from matrix import Matrix

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]


def test_indexing_with_tuple_and_chain():
    m = Matrix(A)
    assert m[0, 1] == 2
    assert m[1, 0] == 3
    assert m[1][1] == 4
    assert m[-1, -1] == 4


def test_indexing_errors():
    m = Matrix(A)
    with pytest.raises(IndexError):
        m[2, 0]
    with pytest.raises(TypeError):
        m[0, 1, 2]


def test_add():
    assert Matrix(A) + Matrix(B) == Matrix([[6, 8], [10, 12]])


def test_add_size_mismatch_rejected():
    with pytest.raises(ValueError):
        Matrix(A) + Matrix([[1, 2, 3]])


def test_multiplication_by_number_on_both_sides():
    assert Matrix(A) * 2 == Matrix([[2, 4], [6, 8]])
    assert 2 * Matrix(A) == Matrix([[2, 4], [6, 8]])
    assert 0 * Matrix(A) == Matrix([[0, 0], [0, 0]])


def test_matrix_multiplication():
    assert Matrix(A) * Matrix(B) == Matrix([[19, 22], [43, 50]])
    wide, tall = Matrix([[1, 2, 3]]), Matrix([[1], [2], [3]])
    assert wide * tall == Matrix([[14]])
    assert (tall * wide).shape == (3, 3)


def test_matrix_multiplication_size_mismatch_rejected():
    with pytest.raises(ValueError):
        Matrix([[1, 2, 3]]) * Matrix([[1, 2, 3]])


def test_operators_do_not_change_operands():
    a, b = Matrix(A), Matrix(B)
    _ = a + b, a * b, a * 3
    assert (a, b) == (Matrix(A), Matrix(B))


def test_equality_and_hash():
    assert Matrix(A) == Matrix([[1.0, 2.0], [3.0, 4.0]])
    assert Matrix(A) != Matrix(B)
    assert Matrix(A) != A
    assert hash(Matrix(A)) == hash(Matrix(A))


def test_str_and_repr():
    assert str(Matrix(A)) == "1 2\n3 4"
    assert repr(Matrix(A)) == "Matrix([[1, 2], [3, 4]])"


@pytest.mark.parametrize("rows", [[], [[]], [[1, 2], [3]], [[], []]])
def test_invalid_shapes_rejected(rows):
    with pytest.raises(ValueError):
        Matrix(rows)


@pytest.mark.parametrize("rows", [[[1, "2"]], "12", 5, [[None]]])
def test_invalid_content_rejected(rows):
    with pytest.raises(TypeError):
        Matrix(rows)


def test_incompatible_types_return_not_implemented():
    m = Matrix(A)
    assert m.__add__(1) is NotImplemented
    assert m.__mul__("2") is NotImplemented
    assert m.__rmul__("2") is NotImplemented
    assert m.__eq__(A) is NotImplemented
    with pytest.raises(TypeError):
        m + 1


def test_source_list_changes_do_not_affect_matrix():
    rows = [[1, 2], [3, 4]]
    m = Matrix(rows)
    rows[0][0] = 99
    assert m[0, 0] == 1
