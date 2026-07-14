"""Модуль вывода помощи пользователю"""

def help_command():
    print("""Команды:
    add <title> [priority=low | medium | high] [due=YYYY-MM-DD] [tags=a,b,c] - Добавить
    list - Показать список
    done <id> - Пометить выполненой
    edit <id> [title=...] [priority...] [due=YYYY-MM-DD] - Изменить
    remove <id> - Удалить
    tags <id> add|remove <tag> - Изменить теги
    help - Помощь  
    exit - Выход""")