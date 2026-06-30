from task_7_4 import validate_email
import pytest


@pytest.mark.parametrize("email, result", [
    ("valid@email.com", True),
    ("1_.Aa@valid.ru", True),
    ("invalid@email", False),
    ("@invalid.com", False),
    ("1@invalid.c", False),
    ("121@invalid.c2", False),
    ("@@invalid.com", False),
])

def test_validate_email(email: str, result: bool):
    'Тестирование функции validate_email'
    assert validate_email(email) == result
