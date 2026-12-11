import pytest

from playlist import Playlist, Song


@pytest.fixture
def playlist():
    return Playlist("Мій", [Song("Щедрик", "Леонтович"),
                            Song("Ой у лузі", "Народна")])


def test_shallow_copy_shares_songs(playlist):
    copy = playlist.shallow_copy()
    copy.songs()[0].title = "Змінено"
    assert playlist.songs()[0].title == "Змінено"


def test_deep_copy_does_not_share_songs(playlist):
    copy = playlist.deep_copy()
    copy.songs()[0].title = "Змінено"
    assert playlist.songs()[0].title == "Щедрик"


def test_copies_have_equal_content(playlist):
    for copy in (playlist.shallow_copy(), playlist.deep_copy()):
        assert [s.title for s in copy.songs()] == ["Щедрик", "Ой у лузі"]
        assert copy.name == "Мій" and copy is not playlist


def test_adding_to_copy_does_not_change_original(playlist):
    for copy in (playlist.shallow_copy(), playlist.deep_copy()):
        copy.add(Song("Нова", "Хтось"))
        assert len(playlist.songs()) == 2


def test_empty_playlist_copies():
    empty = Playlist("Порожній")
    assert empty.shallow_copy().songs() == ()
    assert empty.deep_copy().songs() == ()


def test_deep_copy_creates_new_song_objects(playlist):
    copy = playlist.deep_copy()
    assert all(a is not b for a, b in zip(playlist.songs(), copy.songs()))


def test_invalid_data_rejected(playlist):
    with pytest.raises(TypeError):
        playlist.add("пісня")
    with pytest.raises(ValueError):
        playlist.songs()[0].title = ""
    with pytest.raises(ValueError):
        Song("a", " ")
