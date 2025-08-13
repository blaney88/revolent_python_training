# TODO code a simple version of dice blackjack
# the aim of the game is to get as close to 21 as possible without going over
# the user will roll two die; the total of the die will be added to the users total
# the user will be prompted to hit (roll again) or stick (keep current total)
# ultimately the user will play against the computer
# EXTRA add computer to play against

import random

total = 0

while True:
    die1_value = random.randint(1, 6)
    die2_value = random.randint(1, 6)
    roll_total = die1_value + die2_value

    total += roll_total
    print(f"You rolled: {roll_total}")

    if total > 21:
        print("Bust! You lose.")
        break

    choice = input("hit or stick? (h/s): ").lower()
    if choice == "s":
        print("You stuck at {total}")
        break