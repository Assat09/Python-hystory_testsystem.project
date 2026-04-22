import json


def load_users():
    try:
        with open("data/users.txt", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def save_users(users):
    with open("data/users.txt", "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2, ensure_ascii=False)


def load_questions():
    try:
        with open("data/questions.txt", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print("Questions load error:", e)
        return []


