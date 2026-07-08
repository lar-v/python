orders = [
    {"id": 1, "user": "Anton", "amount": 150, "status": "paid"},
    {"id": 2, "user": "Luba", "amount": 50, "status": "canceled"},
    {"id": 3, "user": "Gena", "amount": 200, "status": "paid"},
    {"id": 4, "user": "Vasya", "amount": 0, "status": "draft"},
    {"id": 5, "user": "Petya", "amount": 100, "status": "paid"},
]


def print_order(order: list):
    for order in orders:
        if order["status"] == "paid" and order["amount"] >= 100:
            print(order["user"], order["amount"])

print_order(orders)

promo_users = [(order["user"], order["amount"]) for order in orders if order["status"] == "paid" and order["amount"] >= 100]

print(*promo_users, sep='\n')


filtered_orders = list(filter(lambda x: x["user"] and x["amount"] >= 100, orders))
print(*filtered_orders, sep='\n')