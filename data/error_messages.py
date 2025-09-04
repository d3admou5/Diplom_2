# error_messages.py

class ErrorMessages:
    # Пользователи
    USER_CREATION_SUCCESS = "User created successfully"
    USER_ALREADY_EXISTS = "User already exists"
    REQUIRED_FIELDS_ERROR = "Email, password and name are required fields"
    LOGIN_SUCCESS = "success"
    INVALID_CREDENTIALS = "email or password are incorrect"

    # Заказы
    NO_INGREDIENTS_ERROR = "Ingredient ids must be provided"
    INVALID_INGREDIENTS_ERROR = "Internal Server Error"
