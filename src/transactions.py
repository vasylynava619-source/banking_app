from data.saved_info import accounts, history
from src.accounts import get_user_account, get_account_by_id, is_blocked, get_status_text, toggle_block
from datetime import datetime

def check_balance(user_name):
    """Перевірка рахунку користувача"""
    acc_id = get_user_account(user_name)
    if not acc_id:
        print("Рахунок не знайдено")
        return

    acc = get_account_by_id(acc_id)
    print(f"""Номер рахунку: {acc_id}
Баланс: {acc['balance']}
Статус: {get_status_text(acc)}""")
    return

def transfer_money(sender_name):
        """Переказ коштів на інший рахунок"""
        sender_acc_id = get_user_account(sender_name)
        if not sender_acc_id:
            print("Рахунок не знайдено.")
            return

        if is_blocked(sender_acc_id):
            print("Ваш рахунок заблоковано. Переказ неможливий.")
            return

        recipient_acc_id = input("Вкажіть ID рахунку отримувача: ").strip().upper()

        if recipient_acc_id == sender_acc_id:
            print("Не можна переказувати кошти самому собі!")
            return

        recipient_acc = get_account_by_id(recipient_acc_id)
        if not recipient_acc:
            print("Рахунок отримувача не знайдено!")
            return

        if is_blocked(recipient_acc_id):
            print("Рахунок отримувача заблоковано!")
            return

        try:
            amount = float(input("Введіть суму переказу: "))
            if amount <= 0:
                print("Сума має бути більшою за 0!")
                return
            if amount > accounts[sender_acc_id]["balance"]:
                print("Недостатньо коштів на рахунку!")
                return
        except ValueError:
            print("Некоректна сума! Введіть число.")
            return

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

        print(f"Успішно переказано {amount:.2f} грн на рахунок {recipient_acc_id}!")

