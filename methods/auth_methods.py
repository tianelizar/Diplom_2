import requests
import allure
from data import Url
from generator import generate_user_data

class AuthMethods:

    @allure.step('создание нового уникального пользователя')
    @staticmethod
    def register_new_user(user_data=None):
        if user_data is None:
            user_data = generate_user_data()
        response = requests.post(Url.BASE_URL + Url.REGISTER_URL, json=user_data)
        
        return response, user_data
    
    @allure.step('авторизация созданного пользователя')  
    @staticmethod 
    def user_login(login_payload):
        response = requests.post(Url.BASE_URL+Url.LOGIN_URL, json=login_payload)
        return response
    
    @allure.step('удаление пользователя') 
    @staticmethod 
    def delete_user(access_token):
        headers = {"Authorization": access_token}
        response = requests.delete(Url.BASE_URL + Url.USER_URL, headers=headers)
        
        return response