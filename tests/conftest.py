import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pytest
import allure
from methods.auth_methods import AuthMethods

# удаление созданного в тесте пользователя
@pytest.fixture
def delete_user_fixture():
    auth = AuthMethods() 
    tokens = []

    def register_token(token):
        tokens.append(token)

    yield register_token

    for token in tokens:
        with allure.step(f'Удаляем пользователя с токеном {token}'):
            auth.delete_user(token)

# создание нового пользователя с последующим удалением
@pytest.fixture
def new_user_with_teardown():
    auth = AuthMethods()
    with allure.step(f'Создаём нового пользователя через регистрацию'):
        response, user_data = auth.register_new_user()
        response_json = response.json()

    login_payload = {
        "email": user_data["email"],
        "password": user_data["password"]
    }
    access_token = response_json.get("accessToken")

    yield {
        "login_payload": login_payload,
        "access_token": access_token
    }

    with allure.step(f'Удаляем пользователя с токеном {access_token}'):
            auth.delete_user(access_token)

# создание и авторизация нового пользователя с последующим удалением
@pytest.fixture
def authorized_user():
    auth = AuthMethods()
    _, user_data = auth.register_new_user()
    login_payload = {"email": user_data["email"], "password": user_data["password"]}
    auth_response = auth.user_login(login_payload)
    access_token = auth_response.json().get("accessToken")
    yield access_token
    auth.delete_user(access_token)