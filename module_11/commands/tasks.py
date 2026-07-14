import datetime
from typing import TypedDict, Optional
from datetime import date

PRIORITIES = {"low", "medium", "high"}

class Task(TypedDict):
    id: int
    title: str
    prio: str
    tags: Optional[list[str]]
    status: str
    due: Optional[date]

def make_task(id_: int, title: str, due: Optional[date] = None, prio: str = "medium", tags: Optional[list[str]] = None) -> Task:
    if prio not in PRIORITIES:
        raise ValueError(f"Неверный приоритет. Допускается только low | medium | high")
    task: Task = {
        "id": id_,
        "title": title,
        "prio": prio,
        "tags": tags,
        "status": "",
        "due": due,
    }
    return task