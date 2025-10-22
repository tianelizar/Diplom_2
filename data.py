class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru/api'
    ORDER_URL = '/orders'
    INGREDIENTS_URL = '/ingredients'
    REGISTER_URL = '/auth/register'
    LOGIN_URL = '/auth/login'
    USER_URL = '/auth/user'

class ExpectedResults:
    success_codes = [200, 201, 202]
    registration_forbidden = 403
    registration_existing_user_body = {
"success": False,
"message": "User already exists"
}
    registration_missing_field = {
"success": False,
"message": "Email, password and name are required fields"
}
    auth_unauthorized = 401
    auth_unauthorized_body = {
"success": False,
"message": "email or password are incorrect"
}
    no_ingredients_bad_request = 400
    no_ingredients_body = {
"success": False,
"message": "Ingredient ids must be provided"
}
    invalid_hash = 500
    unauthorized_body = {
"success": False,
"message": "You should be authorised"
}