import pytest

from playlist import Playlist


def test_incompatible_types_return_not_implemented():
    p = Playlist("Рок", ["A", "B", "C"])
    assert p.__add__(["X"]) is NotImplemented
    assert p.__iadd__(5) is NotImplemented
    with pytest.raises(TypeError):
        p + "X"


def test_invalid_constructor_data_rejected():
    with pytest.raises(ValueError):
        Playlist("")
    with pytest.raises(ValueError):
        Playlist("Рок", ["A", ""])
    with pytest.raises(TypeError):
        Playlist("Рок", "ABC")
    with pytest.raises(TypeError):
        Playlist("Рок", [1])


def test_playlists_are_independent():
    source = ["A"]
    a, b = Playlist("1", source), Playlist("2", source)
    a += "B"
    source.append("Z")
    assert a.songs == ("A", "B")
    assert b.songs == ("A",)


def test_str_and_repr():
    assert str(Playlist("Рок", ["A", "B", "C"])) == "Рок (3)"
    assert repr(Playlist("Рок", ["A"])) == "Playlist('Рок', ['A'])"
