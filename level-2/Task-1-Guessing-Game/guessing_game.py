import random

def start_game():
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0

    print("--- Number Guessing Game ---")
    print("I have thought of a number between 1 and 100. Try to guess it!")

    while True:
        try:
            # Get input from the user
            user_guess = int(input("\nEnter your guess: "))
            attempts += 1

            # Logic to check the guess
            if user_guess > secret_number:
                print("Too high! Try a lower number.")
            elif user_guess < secret_number:
                print("Too low! Try a higher number.")
            else:
                print(f"🎉 Congratulations! You guessed the correct number: {secret_number}")
                print(f"It took you {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid integer!")

# Run the game
if __name__ == "__main__":
    start_game()