import requests
from data import Url
from generator import generate_user_data

class AuthMethods:

    @staticmethod # создание нового уникального пользователя
    def register_new_user(user_data=None):
        if user_data is None:
            user_data = generate_user_data()
        response = requests.post(Url.BASE_URL + Url.REGISTER_URL, json=user_data)
        
        return response, user_data
    
      
    @staticmethod # авторизация созданного пользователя
    def user_login(login_payload):
        response = requests.post(Url.BASE_URL+Url.LOGIN_URL, json=login_payload)
        return response
    
    @staticmethod # удаление пользователя
    def delete_user(access_token):
        headers = {"Authorization": access_token}
        response = requests.delete(Url.BASE_URL + Url.USER_URL, headers=headers)
        
        return response