#вже зареєстровані паролі та ролі для входу
users = {
    "ivan": {"password": "1234", "role": "client"},
    "olga": {"password": "1234", "role": "client"},
    "admin": {"password": "4321", "role": "worker"},
}

#дані про користувачів
accounts = {
    "UA001": {"owner": "ivan", "balance": 1000.0, "blocked": False},
    "UA002": {"owner": "olga", "balance": 500.0, "blocked": False},
}

# Список усіх операцій
history = []