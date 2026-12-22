from data.saved_info import users
from  src.accounts import  create_account

def login(expected_role):
    """Автентифікація користувача за логіном, паролем та роллю"""
    print(f"\n--- Вхід для {'Клієнта' if expected_role == 'client' else 'Працівника'} ---")

    while True:

        try:
            name = input("Введіть логін (або 0 для скасування): \n").strip().lower()
            if name == "0":
                print("Скасовано.")
                return None

            password = input("Введіть пароль: \n").strip()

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
                continue
        else:
            print("Користувача не знайдено!")
            continue


def register():
    """Реєстрація нового клієнта з автоматичним створенням рахунку"""
    print("=== Реєстрація нового клієнта ===")

    while True:
        name = input("Введіть ваш логін: ").strip().lower()

        if not name:
            print("Логін не може бути порожнім!")
            continue

        if name in users:
            print("Вибачте, цей логін вже зайнятий!")
            continue
        break

    password = ""
    while True:
        try:
            password_num = int(input("Введіть новий пароль (тільки цифри, мінімум 4): "))
            password = str(password_num)  # зберігаємо як рядок.

        except ValueError:
            print("Пароль повинен складатися лише з цифр!")
            continue


        if len(password) < 4:
            print("Будь ласка, введіть мінімум 4 цифри!")
            continue
        break

    users[name] = {"password": password, "role": "client"}
    new_acc_id = create_account(name)

    print(f"Реєстрація успішна! Ваш рахунок: {new_acc_id}. Баланс: 0 грн.")
    return
