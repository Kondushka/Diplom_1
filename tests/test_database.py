import pytest

class TestDatabase():
    
    def test_available_buns(self, database):
        buns = database.available_buns()
        assert isinstance(buns, list) and len(buns) == 3
        
    
    def test_available_ngredients(self, database):
        ngredients = database.available_ingredients()
        assert isinstance(ngredients, list) and len(ngredients) == 6