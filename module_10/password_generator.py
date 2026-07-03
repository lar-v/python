import random
import string

passwords = {}

def add_password():
    dom_name = input('Please input your domen: ')
    password = input('Please input your password: ')
    if not password:
        password = generate_password()
        print(f'Сгенерирован пароль {password}')
    passwords.update({dom_name: password})
    print('Пароль успешно добавлен')

def show_password():
    print(passwords)

def delete_password():
    dom_name = input('Please input your domen: ')
    if dom_name in passwords:
        del passwords[dom_name]
        print('Пароль был успешно удалён')
    else:
        print('Не нашли связанных паролей')

def update_password():
    dom_name = input('Please input your domen: ')
    password = input('Please input your password: ')
    if dom_name in passwords:
        passwords.update({dom_name: password})
        print('Пароль был успешно обновлён')
    else:
        print('Не нашли нужного домена')

def generate_password(length: int = 8, use_symbols: bool = True) -> str:
    while type(length) != int or length <= 3:
        print('the password is too short or not numer')
        length = input('Please input the number of length of the password: ')
    letters = string.ascii_letters.lower()
    digits = string.digits
    symbols = '!@#$%&*?'

    result = ''
    base = letters + digits + (symbols if use_symbols else '')

    for _ in range(length):
        result += random.choice(base)
    return result

def show_menu():
    print("1. Показать пароли")
    print('2. Добавить пароли')
    print('3. Обновить пароли')
    print('4. Удалить пароли')
    print('5. Выход')

    user_choice = input('Please input your choice: ')
    if user_choice.isdigit():
        match int(user_choice):
            case 1:
                print('Показать пароли')
                show_password()
            case 2:
                print('Добавить пароли')
                add_password()
            case 3:
                print('Обновить пароли')
                update_password()
            case 4:
                print('Удалить пароли')
                delete_password()
            case 5:
                exit()
            case _:
                print(*'Читайте внимательнее, для кого написаны цифры?')
    else:
        print('Допускается только ввод цифер')

while True:
    show_menu()

