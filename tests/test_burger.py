from unittest.mock import Mock

import pytest

from praktikum.burger import Burger


class TestBurger:
    def test_set_buns_assigns_bun(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun

    def test_add_ingredient_appends_to_list(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        ing = Mock()
        burger.add_ingredient(ing)
        assert burger.ingredients == [ing]

    def test_remove_ingredient_deletes_by_index(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        first, second = Mock(), Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)
        burger.remove_ingredient(0)
        assert burger.ingredients == [second]

    @pytest.mark.parametrize(
        "index,new_index,expected_order",
        [
            (0, 1, ["second", "first", "third"]),
            (2, 0, ["third", "first", "second"]),
        ],
    )
    def test_move_ingredient_reorders_list(self, mock_bun, index, new_index, expected_order):
        burger = Burger()
        burger.set_buns(mock_bun)
        mocks = []
        for label in ["first", "second", "third"]:
            m = Mock()
            m.label = label
            mocks.append(m)
        for m in mocks:
            burger.add_ingredient(m)
        burger.move_ingredient(index, new_index)
        assert [x.label for x in burger.ingredients] == expected_order

    def test_get_price_multiplies_bun_price_by_two_and_adds_ingredients(self, mock_bun):
        mock_bun.get_price.return_value = 50.0
        burger = Burger()
        burger.set_buns(mock_bun)
        ing1, ing2 = Mock(), Mock()
        ing1.get_price.return_value = 10.5
        ing2.get_price.return_value = 20.0
        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        assert burger.get_price() == 130.5

    def test_get_receipt_builds_lines_using_bun_and_ingredient_mock_methods(self, mock_bun):
        mock_bun.get_name.return_value = "Sesame"
        mock_bun.get_price.return_value = 40.0
        sauce = Mock()
        sauce.get_type.return_value = "SAUCE"
        sauce.get_name.return_value = "chili"
        sauce.get_price.return_value = 30.0
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(sauce)
        receipt = burger.get_receipt()
        expected = (
            "(==== Sesame ====)\n"
            "= sauce chili =\n"
            "(==== Sesame ====)\n\n"
            "Price: 110.0"
        )
        assert receipt == expected
