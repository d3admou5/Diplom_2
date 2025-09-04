import pytest
from helpers.user_generator import DataGenerator
from data.error_messages import USER_ALREADY_EXISTS, REQUIRED_FIELDS_ERROR
from methods.user_methods import UserMethods


class TestCreateUser:

    def test_create_unique_user(self, delete_user):
        """Создание уникального пользователя"""
        user_data = DataGenerator.generate_user()
        response = UserMethods.create_user(user_data)
        body = response.json()
        assert response.status_code == 200 and body["success"] is True

        delete_user.append(body["accessToken"])

    def test_create_existing_user(self, delete_user):
        """Создание пользователя, который уже есть в системе"""
        user_data = DataGenerator.generate_user()
        first_response = UserMethods.create_user(user_data)
        delete_user.append(first_response.json()["accessToken"])

        response = UserMethods.create_user(user_data)
        assert response.status_code == 403 and USER_ALREADY_EXISTS in response.text

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, missing_field, delete_user):
        """Создание пользователя с отсутствующим обязательным полем"""
        user_data = DataGenerator.generate_user()
        user_data[missing_field] = ""
        response = UserMethods.create_user(user_data)
        assert response.status_code == 403 and REQUIRED_FIELDS_ERROR in response.text
