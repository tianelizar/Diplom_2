## Дипломный проект. Задание 2: API-тесты для сервиса Stellar Burgers
<hr>

## Студент: Татьяна Елизарова

## <h>Когорта: 28</h>
<hr>

## <h>Инструкция по запуску:</h>

### <h>1. Установите зависимости:</h>

> pip install -r requirements.txt</h>

### <h>2. Запустить все тесты:</h>

> pytest -v

### <h>3. Посмотреть allure-отчет:</h>

> allure serve allure_results


<hr>

<h3 align="left" style="color:green">Project files and description:</h3>

| Название файла          | Содержание файла                  |
|-------------------------|-----------------------------------|
| Tests dir               | Директория с тестами              |
| test_registration.py    | Тесты на регистрацию пользователя |
| test_login.py           | Тесты на авторизацию пользователя |
| test_order.py           | Тесты на создание заказа          |
| conftest.py             | Фикстуры                          |
| generator.py            | Генерация данных пользователя     |
| data.py                 | Файл с URL и ожидаемыми ответами  |
| auth_methods.py         | методы регистрации и авторизации  |
| order_methods.py        | методы создания заказа            |
| requirements.txt        | Файл с зависимостями              |
| allure_results.dir      | Папка с отчетами Allure           |