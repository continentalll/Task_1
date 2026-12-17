from unittest.mock import MagicMock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def mock_bun():
    bun = MagicMock(spec=Bun)
    bun.get_name.return_value = "test bun"
    bun.get_price.return_value = 100.0
    return bun


@pytest.fixture
def mock_sauce():
    sauce = MagicMock(spec=Ingredient)
    sauce.get_name.return_value = "hot sauce"
    sauce.get_price.return_value = 100.0
    sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
    return sauce


@pytest.fixture
def mock_filling():
    filling = MagicMock(spec=Ingredient)
    filling.get_name.return_value = "cutlet"
    filling.get_price.return_value = 200.0
    filling.get_type.return_value = INGREDIENT_TYPE_FILLING
    return filling


def test_set_buns(burger, mock_bun):
    burger.set_buns(mock_bun)
    assert burger.bun == mock_bun


def test_add_ingredient(burger, mock_sauce):
    burger.add_ingredient(mock_sauce)
    assert burger.ingredients == [mock_sauce]


def test_add_multiple_ingredients(burger, mock_sauce, mock_filling):
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    assert burger.ingredients == [mock_sauce, mock_filling]


def test_remove_ingredient(burger, mock_sauce, mock_filling):
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    burger.remove_ingredient(0)
    assert burger.ingredients == [mock_filling]


def test_remove_ingredient_by_last_index(burger, mock_sauce, mock_filling):
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    burger.remove_ingredient(1)
    assert burger.ingredients == [mock_sauce]


def test_move_ingredient(burger, mock_sauce, mock_filling):
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    burger.move_ingredient(0, 1)
    assert burger.ingredients == [mock_filling, mock_sauce]


def test_move_ingredient_to_same_index(burger, mock_sauce, mock_filling):
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    burger.move_ingredient(0, 0)
    assert burger.ingredients == [mock_sauce, mock_filling]


def test_get_price_no_ingredients(burger, mock_bun):
    burger.set_buns(mock_bun)
    assert burger.get_price() == 200.0


def test_get_price_with_ingredients(burger, mock_bun, mock_sauce, mock_filling):
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)
    assert burger.get_price() == 500.0


def test_get_receipt(burger, mock_bun, mock_sauce, mock_filling):
    burger.set_buns(mock_bun)
    burger.add_ingredient(mock_sauce)
    burger.add_ingredient(mock_filling)

    receipt = burger.get_receipt()

    expected = (
        "(==== test bun ====)\n"
        "= sauce hot sauce =\n"
        "= filling cutlet =\n"
        "(==== test bun ====)\n"
        "\n"
        "Price: 500.0"
    )
    assert receipt == expected