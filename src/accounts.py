from data.saved_info import accounts

def get_user_account(user_name):
    """Знаходить ID рахунку за ім'ям власника"""
    for acc_id, data in accounts.items():
        if data["owner"] == user_name:
            return acc_id
    return None

def get_account_by_id(acc_id):
    """Повертає словник рахунку за ID або None"""
    return accounts.get(acc_id)

def is_blocked(acc_id):
    """Перевіряє, чи рахунок заблокований"""
    return accounts[acc_id]["blocked"]

def get_status_text(acc_data):
    """Повертає текстовий статус рахунку"""
    return "Заблоковано" if acc_data["blocked"] else "Активний"

def toggle_block(acc_id):
    """Змінює статус блокування на протилежний"""
    accounts[acc_id]["blocked"] = not accounts[acc_id]["blocked"]
    return accounts[acc_id]["blocked"]

def create_account(user_name):
    """Створює новий рахунок і повертає його ID"""
    new_acc_id = f"UA{len(accounts) + 1:03d}"
    accounts[new_acc_id] = {
        "owner": user_name,
        "balance": 0.0,
        "blocked": False
    }
    return new_acc_id