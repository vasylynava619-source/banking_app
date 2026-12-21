from src.transactions import check_balance, transfer_money, show_history, pay_bill
from src.users import register
from src.worker import view_all_accounts, view_all_history, worker_block_account


def choose_role():
    """Меню 1: Вибрати ким ввійти."""
    while True:
        print("""\n--- Ласкаво просимо в банк ---
Ким ви хочете увійти?
1. Клієнт
2. Працівник банку
3. Зареєструватися
0. Вийти з програми
""")

        choice = input("Ваш вибір: ").strip()

        match choice:
            case "1":
                return "client"
            case "2":
                return "worker"
            case "3":
                register()
            case "0":
                return "exit"
            case _:
                print("Некоректне введення! Будь ласка, введіть цифру з меню.")



def client_menu(user_name):
    """ Меню 2: Вибір для 'Клієнт' """
    while True:
        print("""\n--- Меню клієнта ---
        1. Перевірити баланс
        2. Переказ коштів
        3. Оплатити рахунок
        4. Історія операцій
        0. Вийти""")

        choice = input("Ваш вибір: ")

        match choice:
             case "1":
               check_balance(user_name)
             case "2":
                transfer_money(user_name)
             case "3":
                pay_bill(user_name)
             case "4":
                show_history(user_name)
             case "0":
                print(f"Допобачення, {user_name}! Ви вийшли з акаунту.")
                break
             case _:
                print("Невірний вибір!")



def worker_menu(user_name):
    """ Меню 3: Вибір для 'Працівник" """
    while True:
        print("""\n--- Меню працівника ---
         1. Переглянути баланс рахунку        
         2. Переглянути історію рахунку       
         3. Заблокувати / розблокувати рахунок
         0. Вийти з акаунту""")

        choice = input("Ваш вибір: ")

        match choice:
            case "1":
                view_all_accounts()
            case "2":
                view_all_history()
            case "3":
                worker_block_account()
            case "0":
                print(f"Допобачення, {user_name}! Ви вийшли з акаунту.")
                break
            case _:
             print("Невірний вибір!")

if __name__ == '__main__':

    choose_role()
    client_menu(user_name= 'client')
    worker_menu(user_name='worker')

