import allure
from data.ingredients_data import Ingredient
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods
from data.error_messages import ErrorMessages

@allure.suite("Создание заказов")
class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_authorized_user(self, create_and_delete_user):
        email, password = create_and_delete_user

        with allure.step("Авторизация пользователя и получение токена"):
            login_response = UserMethods.login_user(email, password)
            token = login_response.json().get("accessToken")

        with allure.step("Создание заказа с корректными ингредиентами"):
            response = OrderMethods.create_order(Ingredient.CORRECT, token=token)

        with allure.step("Проверка успешного ответа"):
            assert response.status_code == 200
            assert response.json().get("success") is True

    @allure.title("Создание заказа неавторизованным пользователем")
    def test_create_order_unauthorized_user(self):
        with allure.step("Попытка создать заказ без токена"):
            response = OrderMethods.create_order(Ingredient.CORRECT)

        with allure.step("Проверка кода ответа"):
            assert response.status_code == 401

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, create_and_delete_user):
        email, password = create_and_delete_user
        token = UserMethods.login_user(email, password).json().get("accessToken")

        with allure.step("Попытка создать заказ без ингредиентов"):
            response = OrderMethods.create_order({"ingredients": []}, token=token)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == 400
            assert ErrorMessages.NO_INGREDIENTS_ERROR in response.text

    @allure.title("Создание заказа с невалидным хешем ингредиента")
    def test_create_order_with_invalid_ingredient(self, create_and_delete_user):
        email, password = create_and_delete_user
        token = UserMethods.login_user(email, password).json().get("accessToken")

        with allure.step("Попытка создать заказ с некорректными ингредиентами"):
            response = OrderMethods.create_order(Ingredient.INCORRECT, token=token)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == 500
            assert ErrorMessages.INVALID_INGREDIENTS_ERROR in response.text
