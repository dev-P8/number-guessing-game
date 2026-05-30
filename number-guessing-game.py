# Number Guessing Game
# A simple number guessing game built in Python.

# -> How to play:
# Run the script and try to guess the random number between 1 and 100.
# import random

import random

LOW = 1
HIGH = 100
guesses = []

answer = random.randint(LOW, HIGH)

while True:
    player_input = input(f"Enter a number between {LOW} and {HIGH}: ")

    if not player_input.isdigit():
        print("Please enter a valid number!")
        continue

    player_num = int(player_input)

    if player_num < LOW or player_num > HIGH:
        print("WHAT ARE YOU DOING???! >:(")
        print(f"It needs to be a number between {LOW} and {HIGH}")
        continue

    guesses.append(player_num)

    if player_num < answer:
        print("Too low! Try again.")
    elif player_num > answer:
        print("Too high! Try again.")
    else:
        print("YOU WON!!")
        print(f"It took you {len(guesses)} guesses to find it!")
        for i, guess in enumerate(guesses, start=1):
            print(f"{i}. {guess}")
        break

print("Thanks for playing!")