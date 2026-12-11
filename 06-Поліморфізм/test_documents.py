import pytest

from documents import Document, Html, Markdown, PlainText
from elements import BulletList, Heading, Paragraph


def page():
    return [Heading("Звіт"), Paragraph("Текст"), BulletList(["а", "б"])]


def test_plain_text():
    assert PlainText().render(page()) == "Звіт\n====\n\nТекст\n\n• а\n• б"


def test_markdown():
    assert Markdown().render(page()) == "# Звіт\n\nТекст\n\n- а\n- б"


def test_html():
    assert Html().render(page()) == (
        "<h1>Звіт</h1>\n<p>Текст</p>\n<ul><li>а</li><li>б</li></ul>")


def test_same_elements_give_different_outputs():
    outputs = {type(d).__name__: d.render(page())
               for d in (PlainText(), Markdown(), Html())}
    assert len(set(outputs.values())) == 3


@pytest.mark.parametrize("level, mark", [(1, "="), (2, "-"), (3, "~")])
def test_plain_heading_underlines(level, mark):
    assert PlainText().render([Heading("Ab", level)]) == "Ab\n" + mark * 2


def test_heading_levels_in_markdown_and_html():
    assert Markdown().render([Heading("A", 3)]) == "### A"
    assert Html().render([Heading("A", 6)]) == "<h6>A</h6>"


def test_html_escapes_special_characters():
    result = Html().render([Paragraph("1 < 2 & 3"), BulletList(["<b>"])])
    assert "1 &lt; 2 &amp; 3" in result
    assert "<li>&lt;b&gt;</li>" in result


def test_empty_page_is_empty_string():
    for document in (PlainText(), Markdown(), Html()):
        assert document.render([]) == ""


def test_custom_element_with_accept_is_rendered():
    class Rule:
        def accept(self, document):
            return "-----"

    assert Markdown().render([Rule(), Paragraph("x")]) == "-----\n\nx"


def test_object_without_accept_rejected():
    with pytest.raises(TypeError):
        Markdown().render(["просто рядок"])


def test_isinstance_checks():
    for document in (PlainText(), Markdown(), Html()):
        assert isinstance(document, Document)
    assert not isinstance(Html(), Markdown)


def test_base_document_is_abstract():
    with pytest.raises(NotImplementedError):
        Document().render([Heading("A")])


@pytest.mark.parametrize("factory", [
    lambda: Heading("", 1), lambda: Heading("A", 0), lambda: Heading("A", 7),
    lambda: Paragraph(" "), lambda: BulletList([]), lambda: BulletList([""]),
])
def test_invalid_elements_rejected(factory):
    with pytest.raises(ValueError):
        factory()


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Heading("A", "1")
    with pytest.raises(TypeError):
        Paragraph(None)
    with pytest.raises(TypeError):
        BulletList([1])
