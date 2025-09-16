import pytest



class TestIngredient:
    """
    Модель ингредиента.
    Ингредиент: начинка или соус.
    У ингредиента есть тип (начинка или соус), название и цена.
    """

    
    def test_get_type(self, ingredient, ingredient_data):
        assert ingredient.get_type() == ingredient_data['type']

    def test_get_name(self, ingredient, ingredient_data):
        assert ingredient.get_name() == ingredient_data['name']

    def test_get_price(self, ingredient, ingredient_data):
        assert ingredient.get_price() == ingredient_data['price']
