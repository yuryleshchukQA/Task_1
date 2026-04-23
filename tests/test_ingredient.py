import pytest

from praktikum.ingredient import Ingredient


class TestIngredient:
    @pytest.mark.parametrize(
        "ingredient_type,name,price",
        [
            ("SAUCE", "hot sauce", 100.0),
            ("FILLING", "cutlet", 250.0),
            ("CUSTOM", "extra", 0.0),
        ],
    )
    def test_getters_return_constructor_values(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert (
            ingredient.get_type() == ingredient_type
            and ingredient.get_name() == name
            and ingredient.get_price() == price
        )
