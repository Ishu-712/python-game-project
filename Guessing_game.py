# Guessing Game
# By: Isha Rani

import random



def main():
    print("\nWelcome to the Guessing Game! Let's get started!")
    while True:
        print("   WELCOME TO GUESSING GAME!   ")

        print("----------X----------X----------")


        playing = input("Do you want to play? ")
        if playing.lower() != "yes":
            return

        print("----------X----------X----------")
        name = input("Enter your name: ")

        print(f"\nHello {name}! Let's playyyyyyyy :)")

        print("----------X----------X----------")

        while True:
            top_range = input("Enter the highest number for the range: ").strip()
            if top_range.isdigit() and int(top_range) > 0:
                top_range = int(top_range)
                break
            print("Please type a number larger than 0.")
            
        Guessing_number = random.randint(0, top_range)
        guesses = 0
        max_guesses = 7
        while guesses < max_guesses:
            user_guess = input("Make a guess: ").strip()
            if not user_guess.isdigit():
                print("Please type a number.")
                continue          # doesn't use up a chance
            user_guess = int(user_guess)
            guesses += 1

            if user_guess == Guessing_number:
                print(f"Congratulations {name}! You got it in {guesses} guesses.")
                if guesses <= 3:
                    print("Amazing! Genius level!")
                else:
                    print("Good job!")
                break
            elif user_guess > Guessing_number:
                print("Your guess is too high!")
            else:
                print("Your guess is too low!")
        else:   # runs only if the loop ends without break
            print(f"Sorry {name}, you ran out of chances! Number was {Guessing_number}")

        again = input("Play again? ")
        if again.lower() == "yes":

            print(f"Restarting the game, {name}!")
            continue 
        else:
            print(f"Thanks for playing {name} Goodbye please come again :) !")
            return
