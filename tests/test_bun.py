import pytest

from praktikum.bun import Bun


@pytest.mark.parametrize(
    "name, price",
    [
        ("black bun", 100.0),
        ("white bun", 200.0),
        ("red bun", 300.0),
        ("sesame bun", 150.5),
    ],
)
def test_bun_get_name(name, price):
    bun = Bun(name, price)
    assert bun.get_name() == name


@pytest.mark.parametrize(
    "name, price",
    [
        ("black bun", 100.0),
        ("white bun", 200.0),
        ("red bun", 300.0),
        ("sesame bun", 150.5),
    ],
)
def test_bun_get_price(name, price):
    bun = Bun(name, price)
    assert bun.get_price() == price