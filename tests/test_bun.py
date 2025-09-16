import pytest


class TestBun:
    
    def test_get_name(self, bun, bun_data):
        assert bun.get_name() == bun_data['name']
        
    def test_get_price(self, bun, bun_data):
        assert bun.get_price() == bun_data['price']
        
    