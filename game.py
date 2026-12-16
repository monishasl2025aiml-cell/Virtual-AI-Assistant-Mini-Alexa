# Number guessing game module

import random

MIN_NUMBER = 1
MAX_NUMBER = 20
MAX_ATTEMPTS = 5


def play_guessing_game():

    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts = 0

    print("\nAssistant: Let's play a guessing game!")
    print("I'm thinking of a number between 1 and 20.")
    print("You have 5 attempts.")

    while attempts < MAX_ATTEMPTS:

        try:
            guess = int(input("\nEnter your guess: "))

            if guess < MIN_NUMBER or guess > MAX_NUMBER:
                print("Please enter a number between 1 and 20.")
                continue

            attempts += 1

            if guess == secret_number:
                print("Congratulations! You guessed correctly!")
                print("Attempts used:", attempts)
                return

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            print("Attempts remaining:", MAX_ATTEMPTS - attempts)

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    print("\nGame over! You have used all your attempts.")
    print("The correct number was:", secret_number)