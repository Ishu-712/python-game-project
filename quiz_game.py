# Quiz Game Project
# BY : Isha Rani



import json
import random
from pathlib import Path

QUESTIONS_FILE = Path(__file__).with_name("questions.json")


def main():
    with open(QUESTIONS_FILE, encoding="utf-8") as file:
        data = json.load(file)
    categories = list(data)

    name = input("Enter your name: ")

    while True:
        print("\nChoose a category:")
        for number, category in enumerate(categories, 1):
            print(f"{number}. {category}")

        valid = [str(n) for n in range(1, len(categories) + 1)]
        choice = input("Enter number: ").strip()
        while choice not in valid:
            choice = input("Invalid choice, try again: ").strip()

        questions = data[categories[int(choice) - 1]]
        random.shuffle(questions)
        score = 0

        for q in questions:
            answer = input(q["question"] + " ").strip().lower()
            if answer in q["accepted"]:
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer:", q["display"])

        percentage = score / len(questions) * 100
        print(f"\n{name}, you got {score}/{len(questions)} ({percentage:.1f}%)")

        if input("Play again? ").strip().lower() != "yes":
            return