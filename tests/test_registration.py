import allure
import pytest
from methods.auth_methods import AuthMethods
from data import ExpectedResults
from generator import generate_user_data

@allure.feature("Тесты создания пользователя")
class TestUserRegistration:
    @allure.title('Успешное создание нового пользователя')
    def test_successful_user_creation(self, delete_user_fixture):
        auth = AuthMethods()
        with allure.step('Создать пользователя и получить ответ'):
            response, user_data = auth.register_new_user()

        with allure.step('Получить accessToken для удаления пользователя'):
            response_json = response.json()
            access_token = response_json.get('accessToken')
            delete_user_fixture(access_token)

        with allure.step('Проверить успешный ответ регистрации'):
            response_json = response.json()
            assert response.status_code in ExpectedResults.success_codes, f"Ожидался статус 200 или 201, получен {response.status_code}"
            assert response_json['success'] is True, 'Ожидался success True'
            assert 'user' in response_json, 'В ответе должен быть объект user'
            assert 'accessToken' in response_json, 'В ответе должен быть токен'
            assert response_json['user']['email'] == user_data['email'], 'Email должен совпадать'
            assert response_json['user']['name'] == user_data['name'], 'Имя должно совпадать'

    @allure.title('Ошибка при попытке создать уже зарегистрированного пользователя')
    def test_existing_user_creation_error(self):
        auth = AuthMethods()
        with allure.step('Создать пользователя и получить ответ'):
            _, user_data = auth.register_new_user()

        with allure.step('Повторно создать пользователя с теми же данными'):
            response, _ = auth.register_new_user(user_data)

        with allure.step('Проверить ответ'):
            assert response.status_code == ExpectedResults.registration_forbidden, f"Код ответа не соответствует ожидаемому, получен {response.status_code}"
            assert response.json() == ExpectedResults.registration_existing_user_body, f"Тело ответа не соответствует ожидаемому"

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    @allure.title('Ошибка при отсутствии обязательного поля: {missing_field}')
    def test_missing_required_field(self, missing_field):
        auth = AuthMethods()
        user_data = generate_user_data()
        user_data.pop(missing_field)  

        response = auth.register_new_user(user_data)[0]  

        with allure.step("Проверить код ответа и тело с ошибкой"):
            assert response.status_code == ExpectedResults.registration_forbidden, f"Код ответа не соответствует ожидаемому, получен {response.status_code}"
            assert response.json() == ExpectedResults.registration_missing_field, f"Тело ответа не соответствует ожидаемому"

