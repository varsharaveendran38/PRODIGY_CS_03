"""
Password Complexity Checker
ProDigy Infotech - Task 03

Assesses password strength based on length, uppercase/lowercase letters,
digits and special characters, and gives the user feedback.
"""

import getpass
import string

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty", "abc123",
    "password1", "111111", "iloveyou", "admin", "welcome", "letmein",
    "monkey", "dragon", "football", "login", "passw0rd", "qwerty123",
}

SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop",
             "asdfghjkl", "zxcvbnm"]

LEVELS = [
    (0, "Very Weak"),
    (30, "Weak"),
    (50, "Moderate"),
    (70, "Strong"),
    (90, "Very Strong"),
]


def has_sequence(password: str, length: int = 4) -> bool:
    """True if password contains a run like 'abcd', '1234' or 'qwer' (either direction)."""
    p = password.lower()
    for seq in SEQUENCES:
        for s in (seq, seq[::-1]):
            for i in range(len(s) - length + 1):
                if s[i:i + length] in p:
                    return True
    return False


def has_repeats(password: str, count: int = 3) -> bool:
    """True if the same character appears `count` or more times in a row."""
    run = 1
    for prev, cur in zip(password, password[1:]):
        run = run + 1 if cur == prev else 1
        if run >= count:
            return True
    return False


def check_password(password: str) -> dict:
    """Return a dict with score (0-100), strength label, and feedback list."""
    feedback = []
    score = 0

    # --- Length (up to 40 points) ---
    n = len(password)
    if n >= 16:
        score += 40
    elif n >= 12:
        score += 32
    elif n >= 8:
        score += 20
    else:
        score += n * 2
        feedback.append("Use at least 8 characters (12+ is better).")
    if 8 <= n < 12:
        feedback.append("Make it 12 or more characters for better security.")

    # --- Character variety (15 points each) ---
    checks = [
        (any(c.islower() for c in password), "Add lowercase letters (a-z)."),
        (any(c.isupper() for c in password), "Add uppercase letters (A-Z)."),
        (any(c.isdigit() for c in password), "Add numbers (0-9)."),
        (any(c in string.punctuation for c in password),
         "Add special characters (e.g. ! @ # $ % ^ & *)."),
    ]
    for present, tip in checks:
        if present:
            score += 15
        else:
            feedback.append(tip)

    # --- Penalties ---
    if password.lower() in COMMON_PASSWORDS:
        score = min(score, 10)
        feedback.append("This is a very common password. Avoid it!")
    if has_repeats(password):
        score -= 10
        feedback.append("Avoid repeating the same character 3+ times (e.g. 'aaa').")
    if has_sequence(password):
        score -= 10
        feedback.append("Avoid sequences like 'abcd', '1234' or 'qwerty'.")

    score = max(0, min(100, score))
    strength = [label for threshold, label in LEVELS if score >= threshold][-1]

    if not feedback:
        feedback.append("Great password! Keep it unique and never reuse it.")

    return {"score": score, "strength": strength, "feedback": feedback}


def print_report(result: dict) -> None:
    bar_len = result["score"] // 5
    bar = "#" * bar_len + "-" * (20 - bar_len)
    print(f"\nStrength : {result['strength']}")
    print(f"Score    : {result['score']}/100  [{bar}]")
    print("Feedback :")
    for tip in result["feedback"]:
        print(f"  - {tip}")
    print()


def main() -> None:
    print("=== Password Complexity Checker ===")
    print("Type 'q' to quit. Input is hidden while typing.\n")
    while True:
        password = getpass.getpass("Enter a password to check: ")
        if password.lower() == "q":
            print("Goodbye!")
            break
        if not password:
            print("Please enter a password.")
            continue
        print_report(check_password(password))


if __name__ == "__main__":
    main()