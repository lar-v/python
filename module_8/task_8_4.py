import random

rounds = int(input('Введите количество раундов'))

comp_win_rounds = 0
human_win_rounds = 0
CHOISES = ['камень', 'ножницы', 'бумага']

for i in range(rounds):
    comp_fig = random.choice(CHOISES)
    fig = input('Введите свою фигуру').strip().lower()
    if fig == comp_fig:
        continue
    elif fig == 'камень' and comp_fig == 'бумага':
       comp_win_rounds += 1
    elif comp_fig == 'камень' and fig == 'бумага':
       human_win_rounds += 1
    elif fig == 'ножницы' and comp_fig == 'бумага':
       human_win_rounds += 1
    elif comp_fig == 'ножницы' and fig == 'бумага':
       comp_win_rounds += 1
    elif fig == 'ножницы' and comp_fig == 'камень':
       comp_win_rounds += 1
    elif comp_fig == 'ножницы' and fig == 'камень':
       human_win_rounds += 1

if comp_win_rounds > human_win_rounds:
   print(f'Победил компьютер со счетом {comp_win_rounds} : {human_win_rounds}')
elif comp_win_rounds < human_win_rounds:
   print(f'Победил человек со счетом {human_win_rounds} : {comp_win_rounds}')
else:
   print('Ничья')