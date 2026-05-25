"""Beginner command-line number guessing game."""

import random


def main():
    print("Welcome to the Number Guessing Game!")
    print("Try to guess the number between 1 and 100.")
    print("You have 10 attempts.")

    secret_number = random.randint(1, 100)
    max_attempts = 10

    for attempt in range(1, max_attempts + 1):
        while True:
            guess = input(f"Attempt {attempt}/{max_attempts} - Enter your guess: ")
            if guess.isdigit():
                guess = int(guess)
                break
            print("Please enter a valid whole number.")

        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Congratulations! You guessed the number in {attempt} attempts.")
            break
    else:
        print(f"Game over. The number was {secret_number}.")

    play_again = input("Play again? (y/n): ").strip().lower()
    if play_again == "y":
        print()
        main()
    else:
        print("Thanks for playing!")


if __name__ == "__main__":
    main()
