users = [
    {"name": "  anton ", "age": "25"},
    {"name": "KATE", "age": "30"},
    {"name": "Oleg", "age": "25"}
]


new_users = [{"name": user["name"].strip().lower().capitalize(), "age": int(user["age"])} for user in users]

print(new_users)
