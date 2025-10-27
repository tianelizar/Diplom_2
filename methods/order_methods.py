import requests
import allure
import random
from data import Url


class OrderMethods:

    @allure.step('получить список всех доступных ингредиентов') 
    def get_ingredients(self):
        response = requests.get(Url.BASE_URL+Url.INGREDIENTS_URL)
        return response
    
    @allure.step('получить список всех доступных ингредиентов') 
    def get_ingredients_hashes(self): # получить хэши ингредиентов
        response = self.get_ingredients()
        response_json = response.json()
        ingredients_data = response_json.get("data", [])
        hashes = [ingredient["_id"] for ingredient in ingredients_data if "_id" in ingredient]
        return hashes

    @allure.step('создать заказ') 
    def create_order(self, ingredients_list, headers=None):
        response = requests.post(Url.BASE_URL + Url.ORDER_URL, json={"ingredients": ingredients_list}, headers=headers)
        return response