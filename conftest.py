import pytest
from unittest.mock import Mock
from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.database import Database
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture(params=[
    {"name": "Булка ржаная", "price": 89.30},
    {"name": "Булочка с кунжутом", "price": 100.7},
])
def bun_data(request):
    return request.param


@pytest.fixture()
def bun(bun_data):
    return Bun(bun_data['name'], bun_data['price'])


@pytest.fixture()
def mock_bun(bun_data):
    mock_bun = Mock()
    mock_bun.get_name.return_value = bun_data['name']
    mock_bun.get_price.return_value = bun_data['price']
    return mock_bun



@pytest.fixture(params=[
    {'type':INGREDIENT_TYPE_SAUCE, 'name': 'Кетчуп', 'price': 3.0},
    {'type':INGREDIENT_TYPE_FILLING, 'name': 'Сыр', 'price': 15.0},
])
def ingredient_data(request):
    return request.param


@pytest.fixture()
def ingredient(ingredient_data):
    return Ingredient(ingredient_data['type'], ingredient_data['name'], ingredient_data['price'])


@pytest.fixture()
def mock_ingredient(ingredient_data):
    mock_ingredient = Mock()
    mock_ingredient.get_type.return_value = ingredient_data['type']
    mock_ingredient.get_name.return_value = ingredient_data['name']
    mock_ingredient.get_price.return_value = ingredient_data['price']
    return mock_ingredient

@pytest.fixture()
def mock_ingredient_extra():
    mock_ingredient_extra = Mock()
    mock_ingredient_extra.get_type.return_value = INGREDIENT_TYPE_FILLING
    mock_ingredient_extra.get_name.return_value = 'Куриная котлета'
    mock_ingredient_extra.get_price.return_value = 120.0
    return mock_ingredient_extra


@pytest.fixture()
def burger():
    return Burger()

@pytest.fixture()
def database():
    return Database()
    




