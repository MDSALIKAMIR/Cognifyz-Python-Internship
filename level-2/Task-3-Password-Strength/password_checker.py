import string

def check_password_strength(password):
    length_criteria = len(password) >= 8
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)

    # Criteria scores calculation
    score = sum([length_criteria, has_upper, has_lower, has_digit, has_special])

    # Detail breakdown print statement
    print("\n--- Criteria Analysis ---")
    print(f"Length (>= 8 chars): {'✔️' if length_criteria else '❌'}")
    print(f"Uppercase Letter:    {'✔️' if has_upper else '❌'}")
    print(f"Lowercase Letter:    {'✔️' if has_lower else '❌'}")
    print(f"Digit/Number:        {'✔️' if has_digit else '❌'}")
    print(f"Special Character:   {'✔️' if has_special else '❌'}")

    # Final Strength Evaluation
    if score == 5:
        strength = "Strong 💪"
    elif score >= 3:
        strength = "Moderate ⚠️"
    else:
        strength = "Weak ❌"

    return strength

def main():
    print("--- Password Strength Checker ---")
    user_password = input("Enter your password: ")
    
    result = check_password_strength(user_password)
    print(f"\nOverall Password Strength: {result}")

if __name__ == "__main__":
    main()