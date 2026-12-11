import pytest

from playlist import Playlist


def make():
    return Playlist("Рок", ["A", "B", "C"])


def test_len_and_bool():
    assert len(make()) == 3
    assert make()
    assert not Playlist("Порожній")
    assert len(Playlist("Порожній")) == 0


def test_indexing_including_negative():
    p = make()
    assert p[0] == "A"
    assert p[-1] == "C"
    with pytest.raises(IndexError):
        p[3]


def test_slices_return_playlists():
    part = make()[1:]
    assert isinstance(part, Playlist)
    assert part.songs == ("B", "C")
    assert make()[::2].songs == ("A", "C")
    assert len(make()[5:]) == 0


def test_in_and_for():
    p = make()
    assert "B" in p
    assert "Z" not in p
    assert [song for song in p] == ["A", "B", "C"]
    assert list(p) == ["A", "B", "C"]


def test_add_creates_new_playlist_and_keeps_operands():
    a, b = make(), Playlist("Поп", ["X"])
    c = a + b
    assert c.songs == ("A", "B", "C", "X")
    assert c is not a and c is not b
    assert a.songs == ("A", "B", "C")
    assert b.songs == ("X",)


def test_iadd_appends_song_in_place():
    p = make()
    same = p
    p += "D"
    assert p is same
    assert p.songs == ("A", "B", "C", "D")


def test_iadd_with_playlist_falls_back_to_add():
    a, b = make(), Playlist("Поп", ["X"])
    original = a
    a += b
    assert a is not original
    assert a.songs == ("A", "B", "C", "X")
    assert original.songs == ("A", "B", "C")


def test_invalid_songs_rejected():
    p = make()
    with pytest.raises(ValueError):
        p += "  "
    with pytest.raises(TypeError):
        p += 5
    assert len(p) == 3
