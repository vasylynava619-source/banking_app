from data.saved_info import users
from  src.accounts import  create_account
from colorama import init, Fore

init(autoreset=True)

def login(expected_role):
    """Автентифікація користувача за логіном, паролем та роллю"""
    print(Fore.LIGHTMAGENTA_EX  + f"--- Вхід для {'Клієнта' if expected_role == 'client' else 'Працівника'} ---")

    while True:

        try:
            name = input("Введіть логін (або 0 для скасування):\n ").strip().lower()
            if name == "0":
                print(Fore.LIGHTGREEN_EX + "Скасовано.")
                return None

            password = input("Введіть пароль: \n ").strip()

        except Exception as e:
            print(Fore.RED + f"Сталася помилка при введенні: {e}")
            return None

        if name in users:
            user_data = users[name]
            if user_data["password"] == password and user_data["role"] == expected_role:
                print(Fore.LIGHTMAGENTA_EX + f"Вітаємо, {name}!")
                return name
            else:
                print(Fore.RED + "Невірний пароль або роль!")
                continue
        else:
            print(Fore.RED + "Користувача не знайдено!")
            continue


def register():
    """Реєстрація нового клієнта з автоматичним створенням рахунку"""
    print(Fore.LIGHTMAGENTA_EX +"=== Реєстрація нового клієнта ===")

    while True:
        name = input("Введіть ваш логін: ").strip().lower()

        if not name:
            print(Fore.YELLOW +"Логін не може бути порожнім!")
            continue

        if name in users:
            print(Fore.YELLOW +"Вибачте, цей логін вже зайнятий!")
            continue
        break

    password = ""
    while True:
        try:
            password_num = int(input("Введіть новий пароль (тільки цифри, мінімум 4): "))
            password = str(password_num)  # зберігаємо як рядок.

        except ValueError:
            print(Fore.YELLOW +"Пароль повинен складатися лише з цифр!")
            continue


        if len(password) < 4:
            print(Fore.YELLOW +"Будь ласка, введіть мінімум 4 цифри!")
            continue
        break

    users[name] = {"password": password, "role": "client"}
    new_acc_id = create_account(name)

    print(Fore.GREEN +f"Реєстрація успішна! Ваш рахунок: {new_acc_id}. Баланс: 0 грн.")
    return
