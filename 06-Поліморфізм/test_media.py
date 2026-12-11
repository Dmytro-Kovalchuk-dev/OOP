import pytest

from media import Media, MediaQueue, Podcast, Song, Video


def library():
    return [Song("Щедрик", 180, "Хор"), Podcast("Тех", 3600, "Олена"),
            Video("Кіно", 5400)]


def test_play_of_each_class():
    song, podcast, video = library()
    assert song.play() == "Грає пісня «Щедрик» (Хор)"
    assert podcast.play() == "Грає подкаст «Тех» від Олена"
    assert video.play() == "Йде відео «Кіно» у 1080p"


def test_duration_of_each_class():
    assert [m.duration() for m in library()] == [180, 3600, 5400]


def test_queue_total_duration_and_play_all():
    queue = MediaQueue()
    for item in library():
        queue.add(item)
    assert queue.total_duration() == 9180
    assert queue.play_all() == [m.play() for m in library()]


def test_empty_queue_boundaries():
    queue = MediaQueue()
    assert queue.total_duration() == 0
    assert queue.play_all() == []


def test_queue_keeps_adding_order():
    queue = MediaQueue()
    queue.add(Video("Б", 1))
    queue.add(Song("А", 1, "X"))
    assert queue.play_all()[0].startswith("Йде відео")


def test_queues_are_independent():
    a, b = MediaQueue(), MediaQueue()
    a.add(Video("Кіно", 10))
    assert (b.total_duration(), b.play_all()) == (0, [])


def test_isinstance_checks():
    for item in library():
        assert isinstance(item, Media)
    assert not isinstance(library()[0], Video)


def test_queue_accepts_only_media():
    with pytest.raises(TypeError):
        MediaQueue().add("не медіа")
    with pytest.raises(TypeError):
        MediaQueue().add(None)


def test_base_media_is_abstract():
    with pytest.raises(NotImplementedError):
        Media("Назва", 1).play()


@pytest.mark.parametrize("factory", [
    lambda: Song("А", 0, "X"), lambda: Video("А", -1),
    lambda: Podcast("", 10, "X"), lambda: Song("А", 10, " "),
    lambda: Video("А", 10, ""),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Video("А", "10")
    with pytest.raises(TypeError):
        Song(None, 10, "X")
