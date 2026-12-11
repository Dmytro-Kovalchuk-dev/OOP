import pytest

from files import MemoryFile, Readable, ReadOnlyFile, Writable, copy


def test_interfaces_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Readable()
    with pytest.raises(TypeError):
        Writable()


def test_memory_file_implements_both_interfaces():
    f = MemoryFile("a")
    assert isinstance(f, Readable) and isinstance(f, Writable)


def test_read_only_file_implements_only_readable():
    f = ReadOnlyFile("a")
    assert isinstance(f, Readable)
    assert not isinstance(f, Writable)
    assert not hasattr(f, "write")


def test_memory_file_read_and_write_appends():
    f = MemoryFile("при")
    f.write("віт")
    f.write("")
    assert f.read() == "привіт"
    assert MemoryFile().read() == ""


def test_copy_returns_number_of_characters():
    src, dst = ReadOnlyFile("привіт"), MemoryFile("> ")
    assert copy(src, dst) == 6
    assert dst.read() == "> привіт"
    assert src.read() == "привіт"


def test_copy_between_memory_files_and_empty_source():
    a, b = MemoryFile("текст"), MemoryFile()
    assert copy(a, b) == 5 and b.read() == "текст"
    assert copy(MemoryFile(), b) == 0 and b.read() == "текст"


def test_copy_to_read_only_file_rejected():
    dst = ReadOnlyFile("лише читання")
    with pytest.raises(TypeError):
        copy(MemoryFile("дані"), dst)
    assert dst.read() == "лише читання"


@pytest.mark.parametrize("src", ["рядок", None, 5, object()])
def test_copy_from_non_readable_rejected(src):
    dst = MemoryFile("було")
    with pytest.raises(TypeError):
        copy(src, dst)
    assert dst.read() == "було"


@pytest.mark.parametrize("dst", ["рядок", None, [], object()])
def test_copy_to_non_writable_rejected(dst):
    with pytest.raises(TypeError):
        copy(MemoryFile("дані"), dst)


def test_copy_accepts_any_readable_and_writable_implementations():
    class Upper(Readable):
        def read(self):
            return "ABC"

    class Sink(Writable):
        def __init__(self):
            self.parts = []

        def write(self, text):
            self.parts.append(text)

    sink = Sink()
    assert copy(Upper(), sink) == 3 and sink.parts == ["ABC"]


def test_wrong_content_types_rejected():
    with pytest.raises(TypeError):
        MemoryFile(5)
    with pytest.raises(TypeError):
        ReadOnlyFile(None)
    with pytest.raises(TypeError):
        MemoryFile().write(5)


def test_files_are_independent():
    a, b = MemoryFile("x"), MemoryFile("x")
    a.write("y")
    assert b.read() == "x"
