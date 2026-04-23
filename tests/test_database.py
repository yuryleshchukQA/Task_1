from unittest.mock import patch

import pytest

from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestDatabase:
    def test_available_buns_returns_three_preset_buns(self):
        db = Database()
        buns = db.available_buns()
        names = [b.get_name() for b in buns]
        prices = [b.get_price() for b in buns]
        assert len(buns) == 3 and names == ["black bun", "white bun", "red bun"] and prices == [
            100,
            200,
            300,
        ]

    def test_available_ingredients_lists_sauces_then_fillings(self):
        db = Database()
        ingredients = db.available_ingredients()
        types_ = [i.get_type() for i in ingredients]
        assert len(ingredients) == 6
        assert types_[:3] == [INGREDIENT_TYPE_SAUCE] * 3
        assert types_[3:] == [INGREDIENT_TYPE_FILLING] * 3

    @pytest.mark.parametrize(
        "call_index,expected_name,expected_price",
        [
            (0, "hot sauce", 100),
            (3, "cutlet", 100),
        ],
    )
    def test_ingredient_catalog_matches_expected_entries(self, call_index, expected_name, expected_price):
        db = Database()
        ing = db.available_ingredients()[call_index]
        assert ing.get_name() == expected_name and ing.get_price() == expected_price

    @patch("praktikum.database.Ingredient")
    @patch("praktikum.database.Bun")
    def test_initialization_registers_three_buns_and_six_ingredients(self, mock_bun, mock_ingredient):
        db = Database()
        assert mock_bun.call_count == 3
        assert mock_ingredient.call_count == 6
        assert len(db.available_buns()) == 3 and len(db.available_ingredients()) == 6
