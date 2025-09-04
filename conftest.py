import pytest
import requests
from data.config_urls import Urls
from helpers.user_generator import DataGenerator

@pytest.fixture
def delete_user():
    """Фикстура для удаления пользователей после теста"""
    tokens_to_delete = []
    yield tokens_to_delete
    for token in tokens_to_delete:
        headers = {**Urls.HEADERS, "Authorization": token}
        requests.delete(Urls.DELETE_USER, headers=headers)

@pytest.fixture
def create_user(delete_user):
    """
    Фикстура создаёт нового пользователя и добавляет его токен в delete_user.
    """
    user_data = DataGenerator.generate_user()
    response = requests.post(Urls.CREATE_USER, json=user_data, headers=Urls.HEADERS)
    token = response.json()["accessToken"]
    delete_user.append(token)  # пользователь будет удалён после теста
    return user_data, token
