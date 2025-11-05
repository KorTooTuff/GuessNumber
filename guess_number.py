import random

def play_game(player_name):
    # Generate a random number between 1 and 100
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    print(f"\nWelcome to the Number Guessing Game, {player_name}!")
    print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        try:
            # Get the player's guess
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            # Check if the guess is correct
            if guess == number:
                print(f"\nCongratulations {player_name}! You've guessed the number in {attempts} attempts!")
                return
            elif guess < number:
                print(f"Too low, {player_name}! Try again.")
            else:
                print(f"Too high, {player_name}! Try again.")
            
            # Show remaining attempts
            print(f"You have {max_attempts - attempts} attempts left.")

        except ValueError:
            print("Please enter a valid number!")
            continue

    print(f"\nGame Over! The number was {number}.")

if __name__ == "__main__":
    print("Welcome to the Number Guessing Game!")
    player_name = input("Please enter your name: ")
    
    while True:
        play_game(player_name)
        play_again = input(f"\nWould you like to play again, {player_name}? (yes/no): ").lower()
        if play_again != 'yes':
            print(f"Thanks for playing, {player_name}! Goodbye!")
            break