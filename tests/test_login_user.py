import pytest
import requests
from data.config_urls import Urls
from data.error_messages import INVALID_CREDENTIALS

class TestUserLogin:

    def test_login_existing_user(self, create_user):
        """Вход под существующим пользователем"""
        user_data, _ = create_user
        response = requests.post(Urls.LOGIN,json={"email": user_data["email"], "password": user_data["password"]},headers=Urls.HEADERS)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @pytest.mark.parametrize("email,password", [
        ("wrong_email@example.com", "wrongpass"),
        ("wrong_email@example.com", "correctpass"),
        ("correct_email@example.com", "wrongpass"),
    ])
    def test_login_invalid_credentials(self, email, password):
        """Вход с неверным логином или паролем"""
        response = requests.post(Urls.LOGIN,json={"email": email, "password": password},headers=Urls.HEADERS)
        assert response.status_code == 401
        assert INVALID_CREDENTIALS in response.text
