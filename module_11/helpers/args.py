"""Модуль парсинга аргументов"""
from datetime import datetime, date


def parse_add(args: list[str]):
    if not args:
        raise ValueError(
            "Неправильно переданы аргументы. "
            "Передайте аргументы в формате add <title> [prio=low | medium | high] [due=YYYY-MM-DD] [tags=a,b,c]"
        )
    title: str = args[0]
    prio, due, tags = "medium", None, None
    for arg in args[1:]:
        if arg.startswith("prio="):
           prio = arg.split("=", 1)[1]
        elif arg.startswith("due="):
           due_str = arg.split("=", 1)[1]
           try:
               due = parse_date(due_str)
           except ValueError:
               raise ValueError(
                   f"Неверный формат даты {due_str}. Ожидаем YYYY=MM-DD"
               )
        elif arg.startswith("tags="):
            tags_str = arg.split("=", 1)[1]
            tags = tags_str.split(",")
    return title, prio, due, tags

def parse_date(date_str: str) -> date:
    return datetime.strptime(date_str, "%Y-%m-%d").date()
