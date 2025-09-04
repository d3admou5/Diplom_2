import pytest
import allure
from helpers.user_generator import DataGenerator
from data.error_messages import ErrorMessages
from methods.user_methods import UserMethods

@allure.suite("Пользователи")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, delete_user):
        user_data = DataGenerator.generate_user()

        with allure.step("Регистрация нового пользователя"):
            response = UserMethods.create_user(user_data)
            body = response.json()

        with allure.step("Проверка успешного ответа"):
            assert response.status_code == 200
            assert body.get("success") is True

        with allure.step("Добавление токена пользователя для последующего удаления"):
            delete_user.append(body.get("accessToken"))

    @allure.title("Создание пользователя, который уже существует")
    def test_create_existing_user(self, delete_user):
        user_data = DataGenerator.generate_user()

        with allure.step("Регистрация пользователя впервые"):
            first_response = UserMethods.create_user(user_data)
            delete_user.append(first_response.json().get("accessToken"))

        with allure.step("Попытка зарегистрировать того же пользователя снова"):
            response = UserMethods.create_user(user_data)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == 403
            assert ErrorMessages.USER_ALREADY_EXISTS in response.text

    @allure.title("Создание пользователя с отсутствующим обязательным полем")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, missing_field, delete_user):
        user_data = DataGenerator.generate_user()
        user_data[missing_field] = ""

        with allure.step(f"Попытка создать пользователя без поля '{missing_field}'"):
            response = UserMethods.create_user(user_data)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == 403
            assert ErrorMessages.REQUIRED_FIELDS_ERROR in response.text
