from src.menu import choose_role, client_menu, worker_menu
from src.users import login


def main():
    while True:
        role = choose_role()


        if role == 'exit':
            print("Дякуємо за використання банку. До побачення!")
            break

        user_name = login(role)

        if user_name:
            if role == 'client':
                client_menu(user_name)
            elif role == 'worker':
                worker_menu(user_name)


if __name__ == '__main__':
    main()