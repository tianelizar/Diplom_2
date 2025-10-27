import requests
import allure
import random
from data import Url


class OrderMethods:

    @allure.step('получить список всех доступных ингредиентов') 
    @staticmethod
    def get_ingredients():
        response = requests.get(Url.BASE_URL+Url.INGREDIENTS_URL)
        return response
    
    @allure.step('получить список всех доступных ингредиентов') 
    @staticmethod
    def get_ingredients_hashes(): # получить хэши ингредиентов
        response = OrderMethods.get_ingredients()
        response_json = response.json()
        ingredients_data = response_json.get("data", [])
        hashes = [ingredient["_id"] for ingredient in ingredients_data if "_id" in ingredient]
        return hashes

    @allure.step('создать заказ') 
    @staticmethod
    def create_order(ingredients_list, headers=None):
        response = requests.post(Url.BASE_URL + Url.ORDER_URL, json={"ingredients": ingredients_list}, headers=headers)
        return response