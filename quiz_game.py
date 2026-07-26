# Quiz Game Project
# BY : Isha Rani

import random


def main():
    while True:
        print("   WELCOME TO QUIZ GAME!   ")

        print("----------X----------X----------")

        playing = input("Do you want to play? ")
        if playing.lower() != "yes":
            quit()
        print("----------X----------X----------")
        name = input("Enter your name: ")
        print(f"\nHello {name}! Let's playyyyyyyy :)")
        print("----------X----------X----------")
# CHOOSE CATEGORY
        print("\nChoose a category:")
        print("1. General Knowledge")
        print("2. Bollywood & Entertainment")
        print("3. Cricket")
        print("4. Tech & Computer Science")
        print("5. Fun & Tricky")
        print("6. India Special")
        print("----------X----------X----------")

        score = 0

        while True:
            choice = input("\nEnter number (1-6): ")
            if choice in ["1", "2", "3", "4", "5", "6"]:
                break
            else:
                print("Invalid choice! Please enter a number between 1 and 6")

       

# GAME STARTS BASED ON CATEGORY CHOICE
        if choice == "1":
            print("\n--- GENERAL KNOWLEDGE ---")

            answer = input("Which is the largest ocean in the world? ")
            if answer.lower() == "pacific":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Pacific")

            answer = input("Which country has the most population in the world? ")
            if answer.lower() == "india":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: India")

            answer = input("How many continents are there on Earth? ")
            if answer.lower() == "7" or answer.lower() == "seven":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: 7")

            answer = input("Which is the longest river in the world? ")
            if answer.lower() == "nile":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Nile")

            answer = input("Which planet is closest to the Sun? ")
            if answer.lower() == "mercury":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Mercury")


        elif choice == "2":
            print("\n--- BOLLYWOOD & ENTERTAINMENT ---")

            answer = input("Which Bollywood actor is called King Khan? ")
            if answer.lower() == "shah rukh khan" or answer.lower() == "srk":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Shah Rukh Khan")

            answer = input("Which is the highest grossing Bollywood film of all time? ")
            if answer.lower() == "dangal":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Dangal")

            answer = input("Which actor played the role of Bajrangi in Bajrangi Bhaijaan? ")
            if answer.lower() == "salman khan" or answer.lower() == "salman":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Salman Khan")

            answer = input("Which Bollywood movie features the song Jai Ho? ")
            if answer.lower() == "slumdog millionaire":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Slumdog Millionaire")

            answer = input("Who directed the movie 3 Idiots? ")
            if answer.lower() == "rajkumar hirani":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Rajkumar Hirani")


        elif choice == "3":
            print("\n--- CRICKET ---")

            answer = input("Who has scored the most runs in international cricket? ")
            if answer.lower() == "sachin tendulkar" or answer.lower() == "sachin":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Sachin Tendulkar")

            answer = input("How many players are there in a cricket team? ")
            if answer.lower() == "11" or answer.lower() == "eleven":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: 11")

            answer = input("Which country has won the most Cricket World Cups? ")
            if answer.lower() == "australia":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Australia")

            answer = input("What is the maximum score possible in a single delivery in cricket? ")
            if answer.lower() == "7" or answer.lower() == "seven":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: 7")

            answer = input("Who is known as Captain Cool in Indian cricket? ")
            if answer.lower() == "ms dhoni" or answer.lower() == "dhoni":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: MS Dhoni")


        elif choice == "4":
            print("\n--- TECH & COMPUTER SCIENCE ---")

            answer = input("Who is the founder of Microsoft? ")
            if answer.lower() == "bill gates":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Bill Gates")

            answer = input("What does HTML stand for? ")
            if answer.lower() == "hyper text markup language":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Hyper Text Markup Language")

            answer = input("What does RAM stand for? ")
            if answer.lower() == "random access memory":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Random Access Memory")

            answer = input("Who created the Python programming language? ")
            if answer.lower() == "guido van rossum" or answer.lower() == "guido":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Guido Van Rossum")

            answer = input("What does CPU stand for? ")
            if answer.lower() == "central processing unit":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Central Processing Unit")


        elif choice == "5":
            print("\n--- FUN & TRICKY ---")

            answer = input("How many seconds are in one hour? ")
            if answer.lower() == "3600":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: 3600")

            answer = input("Which animal is known as the ship of the desert? ")
            if answer.lower() == "camel":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Camel")

            answer = input("What is the smallest country in the world? ")
            if answer.lower() == "vatican city" or answer.lower() == "vatican":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Vatican City")

            answer = input("How many bones are in the human body? ")
            if answer.lower() == "206":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: 206")

            answer = input("Which is the fastest animal on land? ")
            if answer.lower() == "cheetah":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Cheetah")


        elif choice == "6":
            print("\n--- INDIA SPECIAL ---")

            answer = input("What is the national animal of India? ")
            if answer.lower() == "bengal tiger" or answer.lower() == "tiger":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Bengal Tiger")

            answer = input("How many states are there in India? ")
            if answer.lower() == "28" or answer.lower() == "twenty eight":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: 28")

            answer = input("Who was the first Prime Minister of India? ")
            if answer.lower() == "jawaharlal nehru" or answer.lower() == "nehru":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Jawaharlal Nehru")

            answer = input("What is the national flower of India? ")
            if answer.lower() == "lotus":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Lotus")

            answer = input("Which city is known as the Pink City of India? ")
            if answer.lower() == "jaipur":
                print("Correct!")
                score += 1
            else:
                print("Incorrect! Answer: Jaipur")

    # FINAL SCOR
        total = 5
        percentage = (score / total) * 100

        print("\n----------X----------X----------")
        print(f"Game Over {name}!")
        print(f"You got {score} out of {total} correct!")
        print(f"You got {percentage:.1f}%")

        if percentage == 100:
            print("Outstanding! Perfect Score!")
        elif percentage >= 80:
            print("Excellent! Amazing performance!")
        elif percentage >= 60:
            print("Good job! Keep practicing!")
        elif percentage >= 40:
            print("Not bad! Try again!")
        else:
            print("Better luck next time you can do better next time !")

        print("----------X----------X----------")

        # IF WANTS TO PLAY AGAIN 
        again = input("\nDo you want to play again? ")
        if again.lower() == "yes":
            print("Restarting the game again :) !!!!")
            continue
        else:
            print(f"Thanks for playing {name} Goodbye please come again :) !")
            return 