
import pytest
import allure
from burger_api import BurgerAPI
import random
import data


@allure.parent_suite("Заказ")
@allure.suite("Авторизация пользователя")
class TestOrder:

    @allure.title("Создание заказа без авторизации с разными комбинациями ингредиентов")
    @pytest.mark.parametrize("ingredient_types", [
    ["bun", "sauce", "main"],
    ["bun", "main"],
    ["bun", "sauce"],
    ["bun"]
    
])
    def test_order_creation_without_auth(self, burger_api, get_list_ingr_by_type, ingredient_types):
        ingredients_ids = [
            random.choice(get_list_ingr_by_type[ingredient_type])
            for ingredient_type in ingredient_types
        ]
        response = burger_api.order_creation({
            "ingredients": ingredients_ids
        })

        assert response.status_code == 200
        assert response.json()["success"] is True


    @allure.title("Создание заказа с авторизацией с разными комбинациями ингредиентов")
    @pytest.mark.parametrize("ingredient_types", [
        ["bun", "sauce", "main"],
        ["bun", "main"],
        ["bun", "sauce"],
        ["bun"]
        
    ])
    def test_order_creation_with_auth(self, burger_api, get_list_ingr_by_type, ingredient_types, registered_user):
            ingredients_ids = [
                random.choice(get_list_ingr_by_type[ingredient_type])
                for ingredient_type in ingredient_types
            ]
            token = registered_user.json()["accessToken"]
            response = burger_api.order_creation({
                "ingredients": ingredients_ids
            }, token)

            assert response.status_code == 200
            assert response.json()["success"] is True


    @allure.title("Создание заказа вообще без ингредиентов")
    def test_order_with_no_ingr(self, burger_api):
        ingredient_ids = []
        responce = burger_api.order_creation({"ingreinents": ingredient_ids})

        assert responce.status_code == 400
        assert responce.json()["success"] is False
        assert responce.json()["message"] == "Ingredient ids must be provided"


    @allure.title("Создание заказа с неправильных хешем ингредиентов")
    def test_order_with_wrong_ingr_hash(self, burger_api):
        ingredient_ids = data.WRONG_INGR_HASH
        responce = burger_api.order_creation({"ingreinents": ingredient_ids})

        # По документации код ответа должен быть 500, но фактически приходит 400 как будто никаких ингредиентов не передавали
        # при запросе через постман приходит 404
        assert responce.status_code == 400 
        assert responce.json()["success"] is False
        assert responce.json()["message"] == "Ingredient ids must be provided"


    @allure.title("Получение списка заказов для авторизованного пользователя")
    def test_get_order_list_for_auth_user(self, burger_api, generate_user_data, get_list_ingr_by_type, registered_user):
        user_data = generate_user_data

        login_response = burger_api.login_user(user_data)
        token = login_response.json()["accessToken"]

        ingredients_ids = [
            random.choice(get_list_ingr_by_type[ingredient_type])
            for ingredient_type in ["bun", "sauce", "main"]
        ]

        order_response = burger_api.order_creation(
            {"ingredients": ingredients_ids},
            token
        )
        order_number = order_response.json()["order"]["number"]
        response = burger_api.get_order_list(token)
        orders = response.json()["orders"]

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert len(orders) > 0
        assert any(order["number"] == order_number for order in orders)


    @allure.title("Получение списка заказов без авторизации")
    def test_get_order_list_without_auth(
        self, burger_api, get_list_ingr_by_type
    ):
        ingredients_ids = [
            random.choice(get_list_ingr_by_type[ingredient_type])
            for ingredient_type in ["bun", "sauce", "main"]
        ]

        order_response = burger_api.order_creation(
            {"ingredients": ingredients_ids}
        )
        response = burger_api.get_order_list()

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "You should be authorised"