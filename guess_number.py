import random

def play_game():
    # Generate a random number between 1 and 100
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        try:
            # Get the player's guess
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            # Check if the guess is correct
            if guess == number:
                print(f"\nCongratulations! You've guessed the number in {attempts} attempts!")
                return
            elif guess < number:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")
            
            # Show remaining attempts
            print(f"You have {max_attempts - attempts} attempts left.")

        except ValueError:
            print("Please enter a valid number!")
            continue

    print(f"\nGame Over! The number was {number}.")

if __name__ == "__main__":
    while True:
        play_game()
        play_again = input("\nWould you like to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing! Goodbye!")
            break