import requests
import allure
from data.config_urls import Urls

class OrderMethods:
    @staticmethod
    @allure.step("Создание заказа через API")
    def create_order(order_data, token=None):
        """Создание заказа"""
        headers = {"Authorization": token} if token else {}
        response = requests.post(Urls.CREATE_ORDER, json=order_data, headers=headers)
        return response
