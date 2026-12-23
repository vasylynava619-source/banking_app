from data.saved_info import history
from src.accounts import get_status_text, get_account_by_id, toggle_block
from tabulate import tabulate
from colorama import init, Fore

init(autoreset=True)


def view_all_accounts():
    """Запитує ID рахунку і показує інформацію лише про одного клієнта"""
    while True:
        acc_id = input("Введіть ID рахунку (або 0 для скасування):\n ").strip().upper()
        acc = get_account_by_id(acc_id)

        if acc_id == "0":
            print(Fore.LIGHTGREEN_EX +"Скасовано.")
            return

        if not acc:
            print(Fore.RED +"Рахунок не знайдено!")
            continue
        break
    table = [
        ["ID", acc_id],
        ["Власник", acc["owner"]],
        ["Баланс", f"{acc['balance']:.2f} грн"],
        ["Статус", get_status_text(acc)]
    ]
    print(tabulate(table, headers=["Поле", "Значення"], tablefmt="fancy_grid"))

def view_all_history():
    """Запитує ID рахунку і показує історію операцій для лише одного рахунку"""
    while True:
        acc_id = input("Введіть ID рахунку (або 0 для скасування): \n").strip().upper()
        acc = get_account_by_id(acc_id)

        if acc_id == "0":
            print(Fore.LIGHTGREEN_EX +"Скасовано.")
            return

        if not acc:
            print(Fore.LIGHTGREEN_EX +"Рахунок не знайдено!")
            continue
        break

    user_ops = [op for op in history if op["from"] == acc_id or op["to"] == acc_id]

    if not user_ops:
        print(Fore.YELLOW +"Операцій для цього рахунку ще немає.")
        return

    print(f"\n\t--- Історія операцій для {acc_id} ---")
    table = []
    for op in user_ops:
        if op["type"] == "payment":
            table.append([op["date"], "Оплата", op["to"], f"{op['amount']:.2f} грн"])
        else:
            if op["from"] == acc_id:
                table.append([op["date"], "Переказ", f"на {op['to']}", f"{op['amount']:.2f} грн"])
            else:
                table.append([op["date"], "Отримано", f"з {op['from']}", f"{op['amount']:.2f} грн"])

    print(tabulate(table, headers=["Дата", "Тип", "Напрямок", "Сума"], tablefmt="fancy_grid"))

def worker_block_account():
    """Блокує або розблоковує рахунок за його ID"""
    while True:
        acc_id = input("Введіть ID рахунку (або 0 для скасування): \n").strip().upper()
        acc = get_account_by_id(acc_id)

        if acc_id == "0":
            print(Fore.LIGHTGREEN_EX +"Скасовано.")
            return

        if not acc:
            print(Fore.RED +"Рахунок не знайдено!")
            continue
        break

    new_state = toggle_block(acc_id)
    status = "заблоковано" if new_state else "розблоковано"
    print(Fore.GREEN +f"Рахунок {acc_id} успішно {status}!")



