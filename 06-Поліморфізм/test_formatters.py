import pytest

from formatters import (
    CensorFormatter, Pipeline, ReverseFormatter, TextFormatter,
    TrimFormatter, UpperFormatter,
)


def test_simple_formatters():
    assert UpperFormatter().format("abc") == "ABC"
    assert ReverseFormatter().format("abc") == "cba"
    assert TrimFormatter().format("  abc \n") == "abc"


def test_censor_masks_words_ignoring_case():
    censor = CensorFormatter(["лайка"])
    assert censor.format("Це ЛАЙКА і лайка") == "Це ***** і *****"


def test_censor_masks_only_whole_words_and_several_words():
    censor = CensorFormatter(["клас", "код"])
    assert censor.format("клас, класика, код") == "****, класика, ***"


def test_censor_treats_special_characters_literally():
    assert CensorFormatter(["a.b"]).format("a.b axb") == "*** axb"


def test_censor_without_words_changes_nothing():
    assert CensorFormatter([]).format("будь-що") == "будь-що"


def test_pipeline_applies_formatters_in_order():
    steps = [TrimFormatter(), CensorFormatter(["лайка"]), UpperFormatter()]
    assert Pipeline(steps).format("  це лайка  ") == "ЦЕ *****"


def test_order_matters():
    censor, reverse = CensorFormatter(["ba"]), ReverseFormatter()
    assert Pipeline([censor, reverse]).format("ab") == "ba"
    assert Pipeline([reverse, censor]).format("ab") == "**"


def test_pipeline_is_a_formatter_and_can_be_nested():
    inner = Pipeline([TrimFormatter(), UpperFormatter()])
    outer = Pipeline([inner, ReverseFormatter()])
    assert isinstance(outer, TextFormatter)
    assert outer.format("  abc ") == "CBA"


def test_empty_pipeline_and_empty_string_boundaries():
    assert Pipeline([]).format("abc") == "abc"
    assert Pipeline([UpperFormatter()]).format("") == ""
    assert TrimFormatter().format("   ") == ""


def test_pipeline_copies_the_list_of_formatters():
    steps = [UpperFormatter()]
    pipeline = Pipeline(steps)
    steps.append(ReverseFormatter())
    assert pipeline.format("ab") == "AB"


def test_base_formatter_is_abstract():
    with pytest.raises(NotImplementedError):
        TextFormatter().format("a")


def test_non_string_input_rejected():
    for formatter in (UpperFormatter(), Pipeline([])):
        with pytest.raises(TypeError):
            formatter.format(5)


def test_invalid_construction_rejected():
    with pytest.raises(ValueError):
        CensorFormatter([""])
    with pytest.raises(TypeError):
        CensorFormatter([5])
    with pytest.raises(TypeError):
        Pipeline(["upper"])
