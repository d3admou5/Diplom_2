import pytest
from helpers.user_generator import DataGenerator
from methods.user_methods import UserMethods

@pytest.fixture
def delete_user():
    """Фикстура для удаления пользователей после теста"""
    tokens_to_delete = []
    yield tokens_to_delete
    for token in tokens_to_delete:
        UserMethods.delete_user(token)

@pytest.fixture(scope='function')
def create_and_delete_user():
    """Фикстура для создания пользователя перед тестом и его удаления после"""
    user_body = DataGenerator.generate_user()
    email = user_body['email']
    password = user_body['password']
    response_create = UserMethods.create_user(user_body)
    response_create.raise_for_status()
    token = response_create.json().get('accessToken')
    yield email, password
    if token:
        UserMethods.delete_user(token)
