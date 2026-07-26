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
            quit()

        print("----------X----------X----------")
        name = input("Enter your name: ")

        print(f"\nHello {name}! Let's playyyyyyyy :)")

        print("----------X----------X----------")

        top_range = input("Type a number: ")

        if top_range.isdigit():
            top_range = int(top_range)

            if top_range <= 0:
                print('Please type a number larger than 0 next time.')
                quit()
        else:
            print('Please type a number next time.')
            quit()

        Guessing_number = random.randint(0, top_range)
        guesses = 0
        max_guesses = 7
        while True:
            guesses += 1
            user_guess = input("Make a guess: ")
            if user_guess.isdigit():
                user_guess = int(user_guess)
            else:
                print('Please type a number next time.')
                continue
            if guesses >= max_guesses:
                print("You ran out of chances! Number was", Guessing_number)
                break

            if user_guess == Guessing_number:
                print(f"Congratulations {name}! You got it! The number was {Guessing_number}")
                break
            elif user_guess > Guessing_number:
                print("Your guess is too high!")
            else:
                print("Your guess is too low!")
                
        max_guesses = 7
        if guesses >= max_guesses:
            print(f"Sorry {name}, you ran out of chances! Number was {Guessing_number}")
            break

        print("You got it in", guesses, "guesses")
        if guesses <= 3:
            print("Amazing! Genius level!")
        elif guesses <= 6:
            print("Good job! you can do better next time!")
        else:
            print("Keep practicing! Better luck next time!")

        again = input("Play again? ")
        if again.lower() == "yes":

            print(f"Restart the program! {name}.")
            continue 
        else:
            print(f"Thanks for playing {name} Goodbye please come again :) !")
            return
