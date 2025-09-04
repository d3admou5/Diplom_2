import requests
from data.config_urls import Urls

class UserMethods:
    @staticmethod
    def create_user(create_body):
        """Регистрация нового пользователя"""
        return requests.post(Urls.CREATE_USER, json=create_body)

    @staticmethod
    def login_user(email, password):
        """Авторизация пользователя"""
        return requests.post(Urls.LOGIN, json={'email': email, 'password': password})

    @staticmethod
    def delete_user(token):
        """Удаление пользователя"""
        return requests.delete(Urls.DELETE_USER, headers={'Authorization': token})
