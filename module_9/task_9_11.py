import random
import string

def generate_password(length: int = 8, use_symbols: bool = True) -> str:
    letters = string.ascii_letters.lower()
    digits = string.digits
    symbols = '!@#$%&*?'

    result = ''
    base = letters + digits + (symbols if use_symbols else '')

    for _ in range(length):
        result += random.choice(base)
    return result

print(generate_password(100, False))
print(generate_password(100, True))