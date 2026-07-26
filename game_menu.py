import Guessing_game
import quiz_game


print("   WELCOME TO GAME SCREEN !!   ")

print("----------X----------X----------")

playing = input("Do you want to play? ")
if playing.lower() != "yes":
        quit()
       
print("----------X----------X----------")

print("Choose a game option of your interest !!")

while True:
        print("\nChoose a game to play:- ")
        print("1. Quiz Game")
        print("2. Guessing Game")
        print("3. Exit")
        print("----------X----------X----------")

        choice = input("\nEnter number (1-3): ")
        if choice == "1":
            quiz_game.main()
        elif choice == "2":
            Guessing_game.main()
        elif choice == "3":
            print("Exiting the game. Goodbye!")
            quit()
        else:
            print("Invalid choice! Please enter a number between 1 and 3")
