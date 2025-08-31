import random

# -------------------------
# Function to display game instructions
# -------------------------
def show_instructions():
    """
    Display instructions for the Number Guessing Game.
    """
    print("\nWelcome to the Number Guessing Game!")
    print("=====================================")
    print("Instructions:")
    print("1. The computer will pick a number between 1 and 100.")
    print("2. Your task is to guess the number.")
    print("3. After each guess, you will be told if it is Too High or Too Low.")
    print("4. Keep guessing until you find the correct number.")
    print("5. You can play again or exit anytime.\n")


# -------------------------
# Function to play one round
# -------------------------
def play_game():
    """
    Play a single round of the number guessing game.
    Returns the number of attempts taken by the player.
    """
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\nI have chosen a number between 1 and 100. Try to guess it!")

    while True:
        try:
            guess_input = input("Enter your guess: ")
        except EOFError:
            print("\nNo input provided. Exiting this round.")
            return attempts

        if not guess_input.strip():
            print("Please enter a number.")
            continue

        try:
            guess = int(guess_input)
            attempts += 1

            if guess == secret_number:
                print(f"Correct! The number was {secret_number}.")
                print(f"You guessed it in {attempts} attempts.")
                return attempts
            elif guess < secret_number:
                print("Too Low! Try a bigger number.")
            else:
                print("Too High! Try a smaller number.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


# -------------------------
# Function to display menu
# -------------------------
def display_menu():
    """
    Display the main menu and return the user's choice.
    """
    print("\nMenu:")
    print("1. Play Game")
    print("2. View High Score")
    print("3. Exit")

    try:
        return input("Choose an option (1-3): ").strip()
    except EOFError:
        return None


# -------------------------
# Main function
# -------------------------
def main():
    show_instructions()
    high_score = None
    games_played = 0

    while True:
        choice = display_menu()

        if choice is None:
            print("\nNo input provided. Exiting the game.")
            break

        if choice == "1":
            games_played += 1
            attempts = play_game()

            # Update high score
            if high_score is None or attempts < high_score:
                high_score = attempts
                print("New High Score!")

        elif choice == "2":
            if high_score is None:
                print("\nNo games played yet. Play a game first!")
            else:
                print(f"\nHigh Score: {high_score} attempts")
                print(f"Total Games Played: {games_played}")

        elif choice == "3":
            print("\nThank you for playing. Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


# -------------------------
# Run the program
# -------------------------
if __name__ == "__main__":
    main()
