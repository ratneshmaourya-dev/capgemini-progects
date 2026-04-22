import random

def dice_rolling_game():
    user_roll = int(input("Press Enter to roll the dice : "))
    computer_roll = random.randint(1, 6)

    print(f"You rolled: {user_roll}")
    print(f"Computer rolled: {computer_roll}")

    if user_roll > computer_roll:
        print("You win!")
    elif user_roll < computer_roll:
        print("Computer wins!")
    else:
        print("It's a tie!")