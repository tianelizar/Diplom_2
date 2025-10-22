import allure
import pytest
from methods.auth_methods import AuthMethods
from data import ExpectedResults

@allure.feature('Тесты авторизации пользователя')
class TestUserAuth:
    @allure.title('Успешная авторизация пользователя')
    def test_login_user_success(self, new_user_with_teardown):
        login_payload = new_user_with_teardown["login_payload"]

        with allure.step("Авторизоваться под созданным пользователем"):
            response = AuthMethods.user_login(login_payload)

        with allure.step("Проверка ответа"):
            assert response.status_code in ExpectedResults.success_codes, f"Ожидался 200, получен {response.status_code}"
            response_json = response.json()
            assert response_json.get("success") is True, "Ожидался success == True"
            assert "accessToken" in response_json, "В ответе должен быть accessToken"
            assert "user" in response_json, "В ответе должен быть объект user"
            assert response_json["user"]["email"] == login_payload["email"], "Email не совпадает"

    @allure.title('Вход с неверным логином или паролем')
    @pytest.mark.parametrize("email,password", [
        ("wrongemail@test.com", "USE_FIXTURE_PASSWORD"),
        ("USE_FIXTURE_EMAIL", "wrongpassword"),
        ("", "USE_FIXTURE_PASSWORD"),
        ("USE_FIXTURE_EMAIL", ""),
        ("", "")
    ])
    def test_login_user_negative(self, new_user_with_teardown, email, password):
        valid_email = new_user_with_teardown["login_payload"]["email"]
        valid_password = new_user_with_teardown["login_payload"]["password"]

        test_email = valid_email if email == "USE_FIXTURE_EMAIL" else email
        test_password = valid_password if password == "USE_FIXTURE_PASSWORD" else password

        login_payload = {
            "email": test_email,
            "password": test_password
        }

        with allure.step(f"Авторизация с email={login_payload['email']} и password={login_payload['password']}"):
            response = AuthMethods.user_login(login_payload)

        with allure.step("Проверить ответ"):
            assert response.status_code == ExpectedResults.auth_unauthorized, f"Вместо ожидаемого статуса получен {response.status_code}"
            assert response.json() == ExpectedResults.auth_unauthorized_body
            
