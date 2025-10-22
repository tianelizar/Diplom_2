import requests
import random
from data import Url


class OrderMethods:

    @staticmethod
    def get_ingredients(): # получить список всех доступных ингредиентов
        response = requests.get(Url.BASE_URL+Url.INGREDIENTS_URL)
        return response
    
    @staticmethod
    def get_ingredients_hashes(): # получить хэши ингредиентов
        response = OrderMethods.get_ingredients()
        response_json = response.json()
        ingredients_data = response_json.get("data", [])
        hashes = [ingredient["_id"] for ingredient in ingredients_data if "_id" in ingredient]
        return hashes

    @staticmethod
    def create_order(ingredients_list, headers=None):
        response = requests.post(Url.BASE_URL + Url.ORDER_URL, json={"ingredients": ingredients_list}, headers=headers)
        return response