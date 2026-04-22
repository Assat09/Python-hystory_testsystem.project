from auth import register, login
from test_sistem import start_test

while True:
    print("\n===== MENU =====")
    print("1. Register")
    print("2. Login & Test")
    print("3. Exit")

    choice = input("Таңдау: ")

    if choice == "1":
        register()

    elif choice == "2":
        user = login()

        if user:
            start_test()

    elif choice == "3":
        break

    else:
        print("Қате таңдау!")
