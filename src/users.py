from data.saved_info import users, accounts

def login(expected_role):
    print(f"\n--- Вхід для {'Клієнта' if expected_role == 'client' else 'Працівника'} ---")

    try:
        name = input("Введіть логін: ").strip().lower()
        password = input("Введіть пароль: ").strip()

    except KeyboardInterrupt:
        # Якщо користувач натиснув Ctrl+C
        print("\n Введення скасовано користувачем.")
        return None
    except Exception as e:
        # Захист від будь-яких інших непередбачуваних помилок
        print(f"\n Сталася помилка при введенні: {e}")
        return None

    if name in users:
        user_data = users[name]
        if user_data["password"] == password and user_data["role"] == expected_role:
            print(f"Вітаємо, {name}!")
            return name
        else:
            print("Невірний пароль або роль!")
            return None
    else:
        print("Користувача не знайдено!")
        return None


def register():
    print("=== Реєстрація нового клієнта ===")
    name = input("Введіть ваш логін: ").strip().lower()

    if name in users:
        print("Вибачте, цей логін вже зайнятий!")
        return None

    try:
        password_num = int(input("Введіть новий пароль (тільки цифри, мінімум 4): "))
        password = str(password_num)  # зберігаємо як рядок.
    except ValueError:
        print("Пароль повинен складатися лише з цифр!")
        return None

    if len(password) < 4:
        print("Будь ласка, введіть мінімум 4 цифри!")
        return None

    # Додаємо користувача
    users[name] = {"password": password, "role": "client"}

    # Створюємо новий рахунок
    new_acc_id = f"UA{len(accounts) + 1:03d}"
    accounts[new_acc_id] = {"owner": name, "balance": 0.0, "blocked": False}

    print(f"Реєстрація успішна! Ваш рахунок: {new_acc_id}. Баланс: 0 грн.")
    return new_acc_id