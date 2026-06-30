import re


def validate_email(email: str):
    "Функция для валидации адреса почты"
    normalized_email: str = email.strip().lower()
    email_pattern = r'^[a-z\d._-]+@[a-z\d.+_-]+\.[a-z]{2,3}$'
    return bool(re.match(email_pattern, normalized_email))
