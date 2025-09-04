import pytest
from data.error_messages import ErrorMessages
from methods.user_methods import UserMethods

class TestUserLogin:

    def test_login_existing_user(self, create_and_delete_user):
        """Вход под существующим пользователем"""
        email, password = create_and_delete_user
        response = UserMethods.login_user(email, password)
        body = response.json()
        assert response.status_code == 200
        assert body["success"] is True

    @pytest.mark.parametrize("email,password", [
        ("wrong_email@example.com", "wrongpass"),
        ("wrong_email@example.com", "correctpass"),
        ("correct_email@example.com", "wrongpass"),
    ])
    def test_login_invalid_credentials(self, email, password):
        """Вход с неверным логином или паролем"""
        response = UserMethods.login_user(email, password)
        assert response.status_code == 401
        assert ErrorMessages.INVALID_CREDENTIALS in response.text
