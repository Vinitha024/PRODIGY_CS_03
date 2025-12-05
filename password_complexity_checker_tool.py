import string

def check_password_strength(password: str):
    """
    Check the strength of a password and return:
    - strength label (string)
    - feedback (list of strings)
    """
    feedback = []
    score = 0

    length = len(password)

    # Handle empty password
    if length == 0:
        return "Very Weak", ["Password is empty. Please enter a password."]

    # --- 1. Length check ---
    if length < 8:
        feedback.append("Use at least 8 characters (12 or more is better).")
    elif 8 <= length < 12:
        score += 1
        feedback.append("Length is okay, but 12+ characters is more secure.")
    else:  # length >= 12
        score += 2
        feedback.append("Good length! 12 or more characters.")

    # --- 2. Character type checks ---
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)

    if has_lower:
        score += 1
    else:
        feedback.append("Add some lowercase letters (a–z).")

    if has_upper:
        score += 1
        # no extra feedback
    else:
        feedback.append("Add some uppercase letters (A–Z).")

    if has_digit:
        score += 1
    else:
        feedback.append("Add at least one number (0–9).")

    if has_special:
        score += 1
    else:
        feedback.append("Add at least one special character (e.g. ! @ # $ % & *).")

    # --- 3. Simple pattern checks ---
    if password.isalpha() or password.isdigit():
        feedback.append("Mix letters, numbers and symbols – avoid only letters or only numbers.")

    if password.lower() in ["password", "admin", "123456", "qwerty"]:
        feedback.append("Avoid very common passwords like 'password', 'admin', '123456'.")

    # --- 4. Map score to a strength label ---
    # Max score ≈ 6 (2 for length, 4 for character types)
    if score <= 2:
        strength = "Weak"
    elif 3 <= score <= 4:
        strength = "Medium"
    elif score == 5:
        strength = "Strong"
    else:  # score >= 6
        strength = "Very Strong"

    return strength, feedback


def main():
    print("=== Password Complexity Checker (Task 3) ===")

    while True:
        password = input("\nEnter a password to check (or 'q' to quit): ")

        if password.lower() == 'q':
            print("Exiting Password Complexity Checker. Goodbye!")
            break

        strength, feedback = check_password_strength(password)

        print("\nPassword strength:", strength)
        print("-" * 40)
        print("Feedback:")
        for item in feedback:
            print("•", item)


if __name__ == "__main__":
    main()
