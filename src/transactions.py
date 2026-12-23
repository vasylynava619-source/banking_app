from data.saved_info import accounts, history
from src.accounts import get_user_account, get_account_by_id, is_blocked, get_status_text
from datetime import datetime
from tabulate import tabulate
from colorama import init, Fore

init(autoreset=True)

amount = 0.0

def check_balance(user_name):
    """Перевірка рахунку користувача"""
    acc_id = get_user_account(user_name)
    if not acc_id:
        print(Fore.RED +"Рахунок не знайдено.")
        return

    acc = get_account_by_id(acc_id)
    table = [
        ["Номер рахунку", acc_id],
        ["Власник", acc["owner"]],
        ["Баланс", f"{acc['balance']:.2f} грн"],
        ["Статус", get_status_text(acc)]
    ]
    print(tabulate(table, headers=["Поле", "Значення"], tablefmt="fancy_grid"))
    return

def transfer_money(sender_name):
        """Переказ коштів на інший рахунок"""
        sender_acc_id = get_user_account(sender_name)
        if not sender_acc_id:
            print(Fore.RED +"Рахунок не знайдено.")
            return

        if is_blocked(sender_acc_id):
            print(Fore.RED +"Ваш рахунок заблоковано. Переказ неможливий.")
            return
        while True:
            recipient_acc_id = input("Вкажіть ID рахунку отримувача:\n ").strip().upper()

            if recipient_acc_id == sender_acc_id:
                print(Fore.YELLOW +"Не можна переказувати кошти самому собі!")
                continue

            recipient_acc = get_account_by_id(recipient_acc_id)
            if not recipient_acc:
                print(Fore.RED +"Рахунок отримувача не знайдено!")
                continue

            if is_blocked(recipient_acc_id):
                print(Fore.RED +"Рахунок отримувача заблоковано!")
                continue
            break

        global amount

        while True:
            try:
                amount = float(input("Введіть суму переказу:\n "))
                if amount <= 0:
                    print(Fore.YELLOW +"Сума має бути більшою за 0!")
                    continue
                if amount > accounts[sender_acc_id]["balance"]:
                    print(Fore.YELLOW +"Недостатньо коштів на рахунку!")
                    continue
                break
            except ValueError:
                print(Fore.RED +"Некоректна сума! Введіть число.")
                continue

        accounts[sender_acc_id]["balance"] -= amount
        accounts[recipient_acc_id]["balance"] += amount

        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        history.append({
            "date": date_str,
            "from": sender_acc_id,
            "to": recipient_acc_id,
            "amount": amount,
            "type": "transfer"
        })

        print(Fore.GREEN +f"Успішно переказано {amount:.2f} грн на рахунок {recipient_acc_id}!")

def pay_bill(user_name):
    """Списання коштів за послугу (оплата рахунку)"""
    acc_id = get_user_account(user_name)
    if not acc_id:
        print(Fore.RED +"Рахунок не знайдено.")
        return
    if is_blocked(acc_id):
        print(Fore.RED +"Рахунок заблоковано. Оплата неможлива.")
        return

    while True:
        service_name=input("Введіть назву послуги:\n").strip().capitalize()
        if not service_name:
            print(Fore.YELLOW +"Назва послуги не може бути порожньою!")
            continue
        break

    global amount

    while True:
        try:
            amount=float(input("Введіть суму для переказу коштів:\n"))
        except ValueError:
            print(Fore.RED +"Некоректне введення. Будь ласка, введіть суму грошей цифрами.")
            continue
        if amount <= 0:
            print(Fore.YELLOW +"Сума переказу не може бути менше 0!")
            continue
        if amount > accounts[acc_id]["balance"]:
            print(Fore.YELLOW +"Сума не може перевищувати рахунок на вашій карті!")
            continue
        break

    if amount < accounts[acc_id]["balance"]:

        accounts[acc_id]["balance"] -= amount

        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        history.append({
            "date": date_str,
            "from": acc_id,
            "to": service_name,
            "amount": amount,
            "type": "payment"
        })

    print(Fore.GREEN +f"Оплата успішна! Сплачено {amount:.2f} грн за послугу: {service_name}")

def show_history(user_name):
    """Історія операцій клієнта"""
    acc_id = get_user_account(user_name)
    if not acc_id:
        return
    user_ops=[op for op in history if op["from"] == acc_id or op["to"] == acc_id]
    if not user_ops:
        print(Fore.YELLOW +"Операцій ще немає.")
        return

    table=[]
    for op in user_ops:
        if op["type"] == "payment":
            table.append([op["date"], "Оплата", op["to"], f"{op['amount']:.2f} грн"])
        else:

         if op["from"] == acc_id:
            table.append([op["date"], "Переказ", f"на {op['to']}", f"{op['amount']:.2f} грн"])
         else:
            table.append([op["date"], "Отримано", f"з {op['from']}", f"{op['amount']:.2f} грн"])

         print(tabulate(table, headers=["Дата", "Тип", "Напрямок", "Сума"], tablefmt="fancy_grid"))

