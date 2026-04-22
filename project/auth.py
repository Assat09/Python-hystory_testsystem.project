
from utils import load_users, save_users

def register():
    users = load_users()

    username = input("Username: ")
    password = input("Password: ")

    users.append({"username": username, "password": password})
    save_users(users)

    print("Register OK!")

def login():
    users = load_users()

    username = input("Username: ")
    password = input("Password: ")

    for user in users:
        if user["username"] == username and user["password"] == password:
            print("Login OK!")
            return user

    print("Қате логин!")
    return None
