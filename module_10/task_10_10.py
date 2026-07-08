visitors_day1 = [101, 102, 103, 101, 104, 105, 101]
visitors_day2 = [101, 108, 100, 101, 105, 107]


unique_visitors_day1 = set(visitors_day1)
print('Уникальные посетители первого дня:', unique_visitors_day1)
unique_visitors_day2 = set(visitors_day2)
print('Уникальные посетители второго дня:', unique_visitors_day2)
unique_visitors = unique_visitors_day1 | unique_visitors_day2
print('Уникальные посетители: ', unique_visitors)
firs_day_visitors = unique_visitors_day1 - unique_visitors_day2
print('Посетили только первый день', firs_day_visitors)
second_day_visitors = unique_visitors_day2 - unique_visitors_day1
print('Посетили только второй день', second_day_visitors)
one_day_visitors = unique_visitors_day1 ^ unique_visitors_day2
print('Посетили только единственный день', one_day_visitors)
two_days_visitors = unique_visitors_day1 & unique_visitors_day2
print('Были оба дня', two_days_visitors)
