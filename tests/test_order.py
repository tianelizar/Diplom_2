import allure
import pytest
import random
from methods.order_methods import OrderMethods
from data import ExpectedResults

@allure.feature('Тесты создания заказа')
class TestOrderCreation:
    @allure.title('Создание заказа с одним ингредиентом и авторизованным пользователем')
    def test_successful_order_one_ingredient(self, authorized_user):
        order = OrderMethods()
        hashes = order.get_ingredients_hashes()
        chosen_ingredient = random.choice(hashes)
        headers = {"Authorization": authorized_user}

        with allure.step('Создать заказ с одним ингредиентом'):
            order = OrderMethods()
            response = order.create_order([chosen_ingredient], headers=headers)

        with allure.step("Проверить ответ"):
            assert response.status_code in ExpectedResults.success_codes, f"Ожидался код успеха, получен {response.status_code}"
            response_json = response.json()
            assert response_json.get("success") is True
            assert "order" in response_json
            assert isinstance(response_json["order"].get("number"), int)

    @allure.title('Создание заказа с несколькими ингредиентами и авторизованным пользователем')
    def test_successful_order_three_ingredients(self, authorized_user):
        order = OrderMethods()
        hashes = order.get_ingredients_hashes()
        chosen_ingredients = hashes[:3]
        headers = {"Authorization": authorized_user}

        with allure.step('Создать заказ с несколькими ингредиентами'):
            response = order.create_order(chosen_ingredients, headers=headers)

        with allure.step("Проверить ответ"):
            assert response.status_code in ExpectedResults.success_codes, f"Ожидался код успеха, получен {response.status_code}"
            response_json = response.json()
            assert response_json.get("success") is True
            assert "order" in response_json
            assert isinstance(response_json["order"].get("number"), int)

    @allure.title('Создание заказа без ингредиентов')
    def test_order_no_ingredients_error(self, authorized_user):
        order = OrderMethods()
        chosen_ingredients = []
        headers = {"Authorization": authorized_user}

        with allure.step('Создать заказ без ингредиентов'):
            response = order.create_order(chosen_ingredients, headers=headers)

        with allure.step("Проверить ответ"):
            assert response.status_code == ExpectedResults.no_ingredients_bad_request, f"Ожидался 400 Bad Request, получен {response.status_code}"
            assert response.json() == ExpectedResults.no_ingredients_body, f"Полученный ответ: {response.json()}"

    @allure.title('Создание заказа с неверным хэшем ингредиентов')
    def test_order_invalid_hash_error(self, authorized_user):
        order = OrderMethods()
        invalid_ingredient = "invalidhash100500"
        headers = {"Authorization": authorized_user}

        with allure.step('Создать заказ без ингредиентов'):
            response = order.create_order([invalid_ingredient], headers=headers)

        with allure.step("Проверить ответ"):
            assert response.status_code == ExpectedResults.invalid_hash

    @allure.title('Создание заказа с неавторизованным пользователем')
    def test_create_order_without_authorization(self):
        order = OrderMethods()
        hashes = order.get_ingredients_hashes()
        chosen_ingredient = hashes[0]

        with allure.step('Попытаться создать заказ без токена авторизации'):
            response = order.create_order([chosen_ingredient])

        with allure.step('Проверить ответ'):
            assert response.status_code == ExpectedResults.auth_unauthorized, f"Ожидался 401 Unauthorized, получен {response.status_code}"
            assert response.json() == ExpectedResults.unauthorized_body, f"Полученный ответ: {response.json()}"
