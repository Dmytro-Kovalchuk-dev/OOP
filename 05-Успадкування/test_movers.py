import pytest

from movers import Duck, Flyer, Mover, Swimmer, Walker, mro_names


def test_duck_move_returns_all_ways_in_mro_order():
    assert Duck("Дональд").move() == ["літає", "плаває", "ходить"]


def test_mro_of_duck():
    expected = ["Duck", "Flyer", "Swimmer", "Walker", "Mover", "object"]
    assert mro_names(Duck) == expected
    assert [c.__name__ for c in Duck.__mro__] == expected


def test_single_classes_return_only_their_own_way():
    assert Flyer("Орел").move() == ["літає"]
    assert Swimmer("Щука").move() == ["плаває"]
    assert Walker("Кіт").move() == ["ходить"]
    assert Mover("Скеля").move() == []


def test_isinstance_checks():
    duck = Duck("Дональд")
    for cls in (Duck, Flyer, Swimmer, Walker, Mover):
        assert isinstance(duck, cls)
    assert not isinstance(Flyer("Орел"), Swimmer)
    assert not isinstance(Walker("Кіт"), Flyer)


def test_parent_constructor_sets_name_through_the_chain():
    assert Duck("  Дональд ").name == "Дональд"


def test_describe():
    assert Duck("Дональд").describe() == "Дональд: літає, плаває, ходить"


def test_move_returns_new_list_each_time():
    duck = Duck("Дональд")
    duck.move().append("літає ще")
    assert duck.move() == ["літає", "плаває", "ходить"]


def test_reversed_base_order_changes_mro_and_result():
    class Penguin(Walker, Swimmer):
        pass

    assert Penguin("Пінгвін").move() == ["ходить", "плаває"]
    assert mro_names(Penguin)[:3] == ["Penguin", "Walker", "Swimmer"]


def test_empty_name_rejected():
    with pytest.raises(ValueError):
        Duck("  ")


def test_non_string_name_rejected():
    with pytest.raises(TypeError):
        Duck(None)
