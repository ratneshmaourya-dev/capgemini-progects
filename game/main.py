from stone_paper_scissors import stone_paper_scissors
from dice_rolling_game import dice_rolling_game

def game_options():
    while True:
        print("Welcome to the game!\n")
        print("1. stone paper scissors\n")
        print("2. dice rolling game\n")
        print("3. Exit\n")

        choice = int(input("Enter your choice(1-3): "))
        if choice == 1:
            stone_paper_scissors()
        elif choice == 2:
            dice_rolling_game()
        elif choice == 3:
            print("Thanks for playing!")
        else:
            print("Invalid choice. Please try again.")
game_options()