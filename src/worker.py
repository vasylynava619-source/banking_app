from data.saved_info import history
from src.accounts import get_status_text, get_account_by_id, toggle_block

def view_all_accounts():
    """Запитує ID рахунку і показує інформацію лише про одного клієнта"""
    while True:
        acc_id = input("Введіть ID рахунку (або 0 для скасування):\n ").strip().upper()
        acc = get_account_by_id(acc_id)

        if acc_id == "0":
            print("Скасовано.")
            return

        if not acc:
            print("Рахунок не знайдено!")
            continue
        break
    print(f"""\n--- Рахунок {acc_id} ---
              Власник: {acc['owner']}
              Баланс: {acc['balance']:.2f} грн.
              Статус: {get_status_text(acc)}""")

def view_all_history():
    """Запитує ID рахунку і показує історію операцій для лише одного рахунку"""
    while True:
        acc_id = input("Введіть ID рахунку (або 0 для скасування): \n").strip().upper()
        acc = get_account_by_id(acc_id)

        if acc_id == "0":
            print("Скасовано.")
            return

        if not acc:
            print("Рахунок не знайдено!")
            continue
        break

    user_ops = [op for op in history if op["from"] == acc_id or op["to"] == acc_id]

    if not user_ops:
        print("Операцій для цього рахунку ще немає.")
        return

    print(f"\n--- Історія операцій для {acc_id} ---")
    for op in user_ops:
        if op["type"] == "payment":
            print(f"[{op['date']}] Оплата: {op['to']} — {op['amount']:.2f} грн")
        else:
            if op["from"] == acc_id:
                print(f"[{op['date']}] Переказ на {op['to']} — {op['amount']:.2f} грн")
            else:
                print(f"[{op['date']}] Отримано з {op['from']} — {op['amount']:.2f} грн")

def worker_block_account():
    """Блокує або розблоковує рахунок за його ID"""
    while True:
        acc_id = input("Введіть ID рахунку (або 0 для скасування): \n").strip().upper()
        acc = get_account_by_id(acc_id)

        if acc_id == "0":
            print("Скасовано.")
            return

        if not acc:
            print("Рахунок не знайдено!")
            continue
        break

    new_state = toggle_block(acc_id)
    status = "заблоковано" if new_state else "розблоковано"
    print(f"Рахунок {acc_id} успішно {status}!")



