import pytest
import allure
from data.error_messages import ErrorMessages
from methods.user_methods import UserMethods

@allure.suite("Пользователи")
class TestUserLogin:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, create_and_delete_user):
        email, password = create_and_delete_user

        with allure.step("Авторизация пользователя"):
            response = UserMethods.login_user(email, password)
            body = response.json()

        with allure.step("Проверка успешного входа"):
            assert response.status_code == 200
            assert body.get("success") is True

    @allure.title("Вход с неверным логином или паролем")
    @pytest.mark.parametrize("email,password", [
        ("wrong_email@example.com", "correctpass"),  # неверный email
        ("correct_email@example.com", "wrongpass"),  # неверный пароль
    ])
    def test_login_invalid_credentials(self, email, password):
        with allure.step(f"Попытка входа с email='{email}' и password='{password}'"):
            response = UserMethods.login_user(email, password)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == 401
            assert ErrorMessages.INVALID_CREDENTIALS in response.text
