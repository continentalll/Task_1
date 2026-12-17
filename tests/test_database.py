from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


def test_available_buns_returns_three_buns():
    db = Database()
    buns = db.available_buns()
    assert len(buns) == 3


def test_available_buns_names_and_prices():
    db = Database()
    buns = db.available_buns()

    expected = [
        ("black bun", 100.0),
        ("white bun", 200.0),
        ("red bun", 300.0),
    ]
    actual = [(bun.get_name(), bun.get_price()) for bun in buns]
    assert actual == expected


def test_available_ingredients_returns_six_ingredients():
    db = Database()
    ingredients = db.available_ingredients()
    assert len(ingredients) == 6


def test_available_ingredients_types_and_names():
    db = Database()
    ingredients = db.available_ingredients()

    expected = [
        (INGREDIENT_TYPE_SAUCE, "hot sauce", 100.0),
        (INGREDIENT_TYPE_SAUCE, "sour cream", 200.0),
        (INGREDIENT_TYPE_SAUCE, "chili sauce", 300.0),
        (INGREDIENT_TYPE_FILLING, "cutlet", 100.0),
        (INGREDIENT_TYPE_FILLING, "dinosaur", 200.0),
        (INGREDIENT_TYPE_FILLING, "sausage", 300.0),
    ]
    actual = [
        (ing.get_type(), ing.get_name(), ing.get_price())
        for ing in ingredients
    ]
    assert actual == expected