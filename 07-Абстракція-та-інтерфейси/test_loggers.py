import io

import pytest

from loggers import Logger, ListLogger, NullLogger, StreamLogger


def test_logger_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Logger()


def test_logger_subclass_without_log_cannot_be_instantiated():
    class Broken(Logger):
        pass

    with pytest.raises(TypeError):
        Broken()


def test_list_logger_collects_entries_in_order():
    logger = ListLogger()
    logger.log("INFO", "старт")
    logger.log("ERROR", "збій")
    assert logger.lines == ["INFO: старт", "ERROR: збій"]


def test_list_logger_lines_is_a_copy():
    logger = ListLogger()
    logger.log("INFO", "a")
    logger.lines.clear()
    assert logger.lines == ["INFO: a"]


def test_stream_logger_writes_lines_to_the_stream():
    stream = io.StringIO()
    logger = StreamLogger(stream)
    logger.log("WARNING", "увага")
    logger.log("INFO", "ok")
    assert stream.getvalue() == "WARNING: увага\nINFO: ok\n"


def test_null_logger_stores_and_prints_nothing(capsys):
    logger = NullLogger()
    logger.log("INFO", "тиша")
    assert capsys.readouterr().out == ""
    assert not hasattr(logger, "lines")


@pytest.mark.parametrize("factory", [
    ListLogger, lambda: StreamLogger(io.StringIO()), NullLogger,
])
def test_all_implementations_validate_the_same_way(factory):
    logger = factory()
    with pytest.raises(ValueError):
        logger.log("DEBUG", "рівень невідомий")
    with pytest.raises(ValueError):
        logger.log("INFO", "  ")
    with pytest.raises(TypeError):
        logger.log("INFO", 123)


def test_rejected_entry_is_not_stored():
    logger = ListLogger()
    with pytest.raises(ValueError):
        logger.log("BAD", "x")
    assert logger.lines == []


def test_all_implementations_are_loggers():
    for logger in (ListLogger(), StreamLogger(io.StringIO()), NullLogger()):
        assert isinstance(logger, Logger)


@pytest.mark.parametrize("stream", [None, "stdout", 5, object()])
def test_stream_must_have_write(stream):
    with pytest.raises(TypeError):
        StreamLogger(stream)


def test_loggers_are_independent():
    a, b = ListLogger(), ListLogger()
    a.log("INFO", "x")
    assert b.lines == []
