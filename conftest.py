import pytest
import requests
from data.config_urls import Urls

@pytest.fixture
def delete_user():
    """Фикстура для удаления пользователей после теста"""
    tokens_to_delete = []
    yield tokens_to_delete
    for token in tokens_to_delete:
        headers = {**Urls.HEADERS, "Authorization": token}
        requests.delete(Urls.DELETE_USER, headers=headers)
