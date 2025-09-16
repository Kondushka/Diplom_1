import pytest

class TestBurger:
    
    def test_set_buns(self, burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun

        
    def test_add_ingredient(self, burger, mock_ingredient):

        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients
        
        
    def test_remove_ingredient(self, burger, mock_ingredient):        
        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients
        
        burger.remove_ingredient(0) 
        assert burger.ingredients == []
        
    def test_move_ingredient(self, burger, mock_ingredient, mock_ingredient_extra):        
        burger.add_ingredient(mock_ingredient)
        burger.add_ingredient(mock_ingredient_extra)
        
        assert burger.ingredients == [mock_ingredient, mock_ingredient_extra]
        
        burger.move_ingredient(1, 0) 
        
        assert burger.ingredients == [mock_ingredient_extra, mock_ingredient]
        
        
    def test_get_price(self, burger, mock_bun, mock_ingredient):
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)    
        expected = mock_bun.get_price.return_value * 2 + mock_ingredient.get_price.return_value
        assert burger.get_price() == expected
        
    
    def test_get_receipt(self, burger, bun, ingredient):
        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        receipt = burger.get_receipt()
        
        assert ingredient.get_name() in receipt and ingredient.get_type().lower() in receipt
