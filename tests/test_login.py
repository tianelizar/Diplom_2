import allure
import pytest
from methods.auth_methods import AuthMethods
from data import ExpectedResults

@allure.feature('Тесты авторизации пользователя')
class TestUserAuth:
    @allure.title('Успешная авторизация пользователя')
    def test_login_user_success(self, new_user_with_teardown):
        auth = AuthMethods()
        login_payload = new_user_with_teardown["login_payload"]

        with allure.step("Авторизоваться под созданным пользователем"):
            response = auth.user_login(login_payload)

        with allure.step("Проверка ответа"):
            assert response.status_code in ExpectedResults.success_codes, f"Ожидался 200, получен {response.status_code}"
            response_json = response.json()
            assert response_json.get("success") is True, "Ожидался success == True"
            assert "accessToken" in response_json, "В ответе должен быть accessToken"
            assert "user" in response_json, "В ответе должен быть объект user"
            assert response_json["user"]["email"] == login_payload["email"], "Email не совпадает"

    @allure.title('Вход с неверным email')
    @pytest.mark.parametrize("email", ["wrongemail@test.com", "",])
    def test_login_invalid_email_error(self, new_user_with_teardown, email):
        auth = AuthMethods()
        valid_password = new_user_with_teardown["login_payload"]["password"]
        login_payload = {
        "email": email,
        "password": valid_password
        }

        with allure.step(f"Авторизация с email={login_payload['email']} и корректным password"):
            response = auth.user_login(login_payload)

        with allure.step("Проверить ответ"):
            assert response.status_code == ExpectedResults.auth_unauthorized, f"Вместо ожидаемого статуса получен {response.status_code}"
            assert response.json() == ExpectedResults.auth_unauthorized_body, f"Вместо ожидаемого ответа получен {response.json()}"


    @allure.title('Вход с неверным паролем')
    @pytest.mark.parametrize("password", ["wrongpassword", "",])
    def test_login_invalid_password_error(self, new_user_with_teardown, password):
        auth = AuthMethods()
        valid_email = new_user_with_teardown["login_payload"]["email"]
        login_payload = {
        "email": valid_email,
        "password": password
        }

        with allure.step(f"Авторизация с корректным email и password={login_payload['password']}"):
            response = auth.user_login(login_payload)

        with allure.step("Проверить ответ"):
            assert response.status_code == ExpectedResults.auth_unauthorized, f"Вместо ожидаемого статуса получен {response.status_code}"
            assert response.json() == ExpectedResults.auth_unauthorized_body, f"Вместо ожидаемого ответа получен {response.json()}"
            
