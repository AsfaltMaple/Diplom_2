import pytest
from burger_api import BurgerAPI
import helpers
import requests
import data


@pytest.fixture
def burger_api():
    return BurgerAPI()

@pytest.fixture
def generate_user_data():
    return helpers.generate_user_data()

@pytest.fixture
def registered_user(burger_api, generate_user_data):
    response = burger_api.user_registration(generate_user_data)
    token = response.json().get("accessToken")

    yield response

    if token:
        burger_api.delete_user(token)

@pytest.fixture
def updated_user_data():
    return helpers.generate_user_data()

@pytest.fixture
def get_list_ingr_by_type(burger_api):
    responce = burger_api.get_ingredients()
    ingredients = responce.json()["data"]
    
    return {
        "bun": [item["_id"] for item in ingredients if item["type"] == "bun"],
        "sauce": [item["_id"] for item in ingredients if item["type"] == "sauce"],
        "main": [item["_id"] for item in ingredients if item["type"] == "main"]
    }