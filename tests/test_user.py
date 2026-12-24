#import helpers
import pytest
import allure
from burger_api import BurgerAPI

@allure.parent_suite("Пользатель")
@allure.suite("Создание пользователя")
class TestUserCreation:

    @allure.title("Регистрация нового пользователя")
    def test_user_first_time_registration(self, registered_user):
        #response = burger_api.user_registration(registered_user)
        #регистрация пользователя (и последующее удаление) происходит в фикстуре registered_user, поэтому здесь просто проверяем статус код
        assert registered_user.status_code == 200 #По документации, успешная регистрация возвращает 201. Но фактически возвращается 200с(в том числе через Postman). Поэтому проверяем на 200.

    @allure.title("Повторное создание пользователя с уже использованными данными")
    def test_user_registration_with_existing_email(self, burger_api, generate_user_data, registered_user):
        repited_registration = burger_api.user_registration(generate_user_data)

        assert repited_registration.status_code == 403
        assert repited_registration.json()["message"] == "User already exists"

    @allure.title("Регистрация пользователя без указания обязательного поля")
    @pytest.mark.parametrize("missing_field", [
        "email",
        "password",
        "name"
    ])
    def test_user_registration_without_required_field(
        self, burger_api, generate_user_data, registered_user, missing_field
    ):
        user_data = generate_user_data.copy()
        user_data.pop(missing_field)

        response = burger_api.user_registration(user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "Email, password and name are required fields"

@allure.parent_suite("Пользатель")
@allure.suite("Авторизация пользователя")
class TestUserAuth:
    @allure.title("Логин пользователя с корректными данными")
    def test_user_login_with_correct_data(self, burger_api, generate_user_data, registered_user):
        
        response = burger_api.login_user(generate_user_data)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()

    @allure.title("Логин пользователя c 1 отсутствующим обязательным полем")
    @pytest.mark.parametrize("missing_field", [
        "email",
        "password"
    ])
    def test_user_login_with_missing_required_field(
        self, burger_api, generate_user_data, missing_field, registered_user
    ):
        user_data = generate_user_data.copy()
        user_data.pop(missing_field)

        response = burger_api.login_user(user_data)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"


    @allure.title("Логин пользователя с один неверным значением обязательного поля")
    @pytest.mark.parametrize("incorrect_field", [
        "email",
        "password"
    ])
    def test_user_login_with_incorrect_field(
        self, burger_api, generate_user_data, incorrect_field, registered_user):
        user_data = generate_user_data.copy()
        user_data[incorrect_field] = "incorrect_value"

        response = burger_api.login_user(user_data)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"


@allure.parent_suite("Пользатель")
@allure.suite("Обновление пользователя")
class TestUserDataUpdate:
    @allure.title("Обновление данных пользователя с корректными данными")
    @pytest.mark.parametrize("field", ["email", "name"])
    def test_update_user_data_with_auth(self, burger_api, field, updated_user_data, registered_user):
        
        token = registered_user.json()["accessToken"]
        update_data = {field: updated_user_data[field]}
        response = burger_api.update_user_data(update_data, token)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Обновление данных пользователя с корректными данными")
    @pytest.mark.parametrize("field", ["email", "name"])
    def test_update_user_data_without_auth(self, burger_api, field, updated_user_data, registered_user):
            
        update_data = {field: updated_user_data[field]}
        response = burger_api.update_user_data(update_data)
    
        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "You should be authorised"

