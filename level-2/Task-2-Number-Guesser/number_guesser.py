import random

def custom_range_guessing_game():
    print("--- Custom Range Number Guessing Game ---")
    
    # Get range setup from the user
    while True:
        try:
            min_val = int(input("Enter minimum number (e.g., 1): "))
            max_val = int(input("Enter maximum number (e.g., 100): "))
            
            if min_val >= max_val:
                print("Maximum number must be greater than minimum! Try again.")
                continue
            break
        except ValueError:
            print("Please enter valid integers!")

    # Generate random number within the specified range
    secret_number = random.randint(min_val, max_val)
    attempts = 0

    print(f"\nI have thought of a number between {min_val} and {max_val}. Start guessing!")

    # Main game loop
    while True:
        try:
            user_guess = int(input("Enter your guess: "))
            attempts += 1

            if user_guess > secret_number:
                print("Too high! (Your guess is GREATER than the target number. Try lower.)")
            elif user_guess < secret_number:
                print("Too low! (Your guess is SMALLER than the target number. Try higher.)")
            else:
                print(f"🎉 Great job! The correct number was {secret_number}.")
                print(f"You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid integer!")

if __name__ == "__main__":
    custom_range_guessing_game()