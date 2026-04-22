from utils import load_questions


def start_test():
    questions = load_questions()

    score = 0
    print("\nТест басталды!\n")

    for q in questions:
        print(q["question"])

        for i, opt in enumerate(q["options"], start=1):
            print(i, ")", opt)

        answer = input("Жауап (номер): ")

        if not answer.isdigit():
            print("Қате!")
            continue

        answer = int(answer)

        if answer < 1 or answer > len(q["options"]):
            print("Қате диапазон!")
            continue

        if q["options"][answer - 1] == q["answer"]:
            score += 1

    print(f"\nҰпай: {score}/{len(questions)}")
    return score
