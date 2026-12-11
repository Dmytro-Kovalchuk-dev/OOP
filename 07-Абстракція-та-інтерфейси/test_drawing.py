import pytest

from drawing import Circle, Drawable, Label, render_all


def test_protocol_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Drawable()


def test_classes_do_not_inherit_the_protocol():
    for cls in (Circle, Label):
        assert Drawable not in cls.__mro__


def test_structural_isinstance_and_issubclass():
    assert isinstance(Circle(1), Drawable)
    assert isinstance(Label("a"), Drawable)
    assert issubclass(Circle, Drawable) and issubclass(Label, Drawable)
    assert not isinstance("рядок", Drawable)
    assert not isinstance(42, Drawable)


def test_render_all_draws_only_what_matches_the_protocol():
    scene = [Circle(2), "рядок", Label("Привіт"), 42, None, Circle(0.5)]
    assert render_all(scene) == ["(коло r=2)", "[Привіт]", "(коло r=0.5)"]


def test_render_all_boundaries():
    assert render_all([]) == []
    assert render_all([1, "a", None]) == []


def test_any_class_with_draw_is_accepted():
    class Square:
        def draw(self):
            return "[]"

    assert isinstance(Square(), Drawable)
    assert render_all([Square(), Label("x")]) == ["[]", "[x]"]


def test_render_all_accepts_any_iterable():
    assert render_all(item for item in [Label("a")]) == ["[a]"]


def test_label_text_is_stripped():
    assert Label("  Привіт ").draw() == "[Привіт]"


@pytest.mark.parametrize("factory", [
    lambda: Circle(0), lambda: Circle(-1), lambda: Label(""),
    lambda: Label("   "),
])
def test_invalid_values_rejected(factory):
    with pytest.raises(ValueError):
        factory()


def test_wrong_types_rejected():
    with pytest.raises(TypeError):
        Circle("1")
    with pytest.raises(TypeError):
        Label(None)
