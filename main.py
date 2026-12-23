from src.menu import choose_role, client_menu, worker_menu
from src.users import login
from colorama import init, Fore

init(autoreset=True)


def main():
    while True:
        role = choose_role()


        if role == 'exit':
            print(Fore.MAGENTA + "Дякуємо за використання банку. До побачення!")
            break

        user_name = login(role)

        if user_name:
            if role == 'client':
                client_menu(user_name)
            elif role == 'worker':
                worker_menu(user_name)


if __name__ == '__main__':
    main()