import pytest
import requests
from helpers.user_generator import DataGenerator
from data.config_urls import Urls
from data.error_messages import USER_ALREADY_EXISTS, REQUIRED_FIELDS_ERROR


class TestCreateUser:

    def test_create_unique_user(self, delete_user):
        """Создание уникального пользователя"""
        user_data = DataGenerator.generate_user()
        response = requests.post(Urls.CREATE_USER, json=user_data, headers=Urls.HEADERS)
        assert response.status_code == 200 and response.json()["success"] is True

        # Добавляем токен в фикстуру, чтобы удалить пользователя после теста
        token = response.json()["accessToken"]
        delete_user.append(token)

    def test_create_existing_user(self, delete_user):
        """Создание пользователя который уже есть в системе"""
        user_data = DataGenerator.generate_user()
        first_response = requests.post(Urls.CREATE_USER, json=user_data, headers=Urls.HEADERS)
        delete_user.append(first_response.json()["accessToken"])

        response = requests.post(Urls.CREATE_USER, json=user_data, headers=Urls.HEADERS)
        assert response.status_code == 403 and USER_ALREADY_EXISTS in response.text

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, missing_field, delete_user):
        """Создание пользователя с некорректными данными через Faker"""
        user_data = DataGenerator.generate_user()
        user_data[missing_field] = ""
        response = requests.post(Urls.CREATE_USER, json=user_data, headers=Urls.HEADERS)
        assert response.status_code == 403 and REQUIRED_FIELDS_ERROR in response.text
