import pytest

from filesystem import File, Folder


@pytest.fixture
def tree():
    root = Folder("root")
    root.add_file("a.txt", 10)
    docs = root.add_folder("docs")
    docs.add_file("b.txt", 20)
    docs.add_folder("empty")
    docs.add_folder("deep").add_file("c.txt", 5)
    return root


def test_total_size_and_count_are_recursive(tree):
    assert tree.total_size() == 35 and tree.count_files() == 3


def test_empty_folder():
    folder = Folder("x")
    assert folder.total_size() == 0 and folder.count_files() == 0


def test_find_returns_full_path(tree):
    assert tree.find("a.txt") == "root/a.txt"
    assert tree.find("c.txt") == "root/docs/deep/c.txt"
    assert tree.find("deep") == "root/docs/deep"
    assert tree.find("root") == "root"


def test_find_missing_returns_none(tree):
    assert tree.find("zzz") is None
    assert Folder("x").find("a") is None


def test_subfolder_computes_its_own_values(tree):
    docs = tree.children()[1]
    assert docs.total_size() == 25 and docs.find("c.txt") == (
        "docs/deep/c.txt")


def test_children_is_read_only_tuple(tree):
    assert isinstance(tree.children(), tuple)
    with pytest.raises(AttributeError):
        tree.children()[0].name = "x"


def test_zero_size_file_allowed():
    assert File("z", 0).total_size() == 0


@pytest.mark.parametrize("name", ["", " ", "a/b"])
def test_invalid_names_rejected(name):
    with pytest.raises(ValueError):
        Folder("x").add_file(name, 1)


def test_duplicate_names_and_bad_sizes_rejected(tree):
    with pytest.raises(ValueError):
        tree.add_folder("a.txt")
    with pytest.raises(ValueError):
        File("f", -1)
    with pytest.raises(TypeError):
        File("f", 1.5)
