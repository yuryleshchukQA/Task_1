import pytest

from praktikum.bun import Bun


class TestBun:
    @pytest.mark.parametrize(
        "name,price",
        [
            ("black bun", 100.0),
            ("white bun", 200.5),
            (" gluten free ", 0.01),
        ],
    )
    def test_get_name_and_get_price_return_constructor_values(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name and bun.get_price() == price
