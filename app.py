import sys
sys.stdout.reconfigure(encoding='utf-8')

name, price = 'Коля', 2345.95

EMAIL = (f'Здравствуйте, {name}!\n'
      f'Ваш счет к оплате {price} p\n'
      f'{"-" * 30}\n'
      'Прошу оплатить сегодня')

print(EMAIL)
