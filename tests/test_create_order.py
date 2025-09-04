from data.ingredients_data import Ingredient
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods
from data.error_messages import ErrorMessages

class TestCreateOrder:

    def test_create_order_authorized_user(self, create_and_delete_user):
        """Создание заказа авторизованным пользователем"""
        email, password = create_and_delete_user
        login_response = UserMethods.login_user(email, password)
        token = login_response.json().get("accessToken")
        response = OrderMethods.create_order(Ingredient.correct, token=token)
        assert response.status_code == 200
        assert response.json().get("success") is True

    def test_create_order_unauthorized_user(self):
        """Создание заказа неавторизованным пользователем"""
        response = OrderMethods.create_order(Ingredient.correct)
        assert response.status_code == 200

    def test_create_order_without_ingredients(self, create_and_delete_user):
        """Создание заказа без ингредиентов"""
        email, password = create_and_delete_user
        token = UserMethods.login_user(email, password).json().get("accessToken")
        response = OrderMethods.create_order({"ingredients": []}, token=token)
        assert response.status_code == 400
        assert ErrorMessages.NO_INGREDIENTS_ERROR in response.text

    def test_create_order_with_invalid_ingredient(self, create_and_delete_user):
        """Создание заказа с невалидным хешем ингредиента"""
        email, password = create_and_delete_user
        token = UserMethods.login_user(email, password).json().get("accessToken")
        response = OrderMethods.create_order(Ingredient.incorrect, token=token)
        assert response.status_code == 500
        assert ErrorMessages.INVALID_INGREDIENTS_ERROR in response.text
