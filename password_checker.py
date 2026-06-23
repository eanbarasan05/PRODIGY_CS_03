import re
import math
import random
import string
import os
from datetime import datetime

# ==========================================
# ADVANCED PASSWORD COMPLEXITY CHECKER
# ==========================================

HISTORY_FILE = "password_history.txt"

COMMON_PASSWORDS = {
    "password", "123456", "123456789", "admin",
    "welcome", "qwerty", "abc123", "letmein",
    "password123", "123123", "000000", "111111",
    "iloveyou", "football", "monkey", "dragon"
}

# ANSI COLORS
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"


# ==========================================
# PASSWORD GENERATOR
# ==========================================
def generate_password(length=16):
    chars = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        string.punctuation
    )

    while True:
        password = ''.join(random.choice(chars) for _ in range(length))

        if (any(c.isupper() for c in password) and
            any(c.islower() for c in password) and
            any(c.isdigit() for c in password) and
            any(c in string.punctuation for c in password)):
            return password


# ==========================================
# ENTROPY CALCULATION
# ==========================================
def calculate_entropy(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26

    if re.search(r"[A-Z]", password):
        pool += 26

    if re.search(r"[0-9]", password):
        pool += 10

    if re.search(r"[^A-Za-z0-9]", password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


# ==========================================
# PATTERN DETECTION
# ==========================================
def has_sequential_pattern(password):
    sequences = [
        "abcdefghijklmnopqrstuvwxyz",
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        "0123456789"
    ]

    for seq in sequences:
        for i in range(len(seq) - 4):
            if seq[i:i+5] in password:
                return True
    return False


def has_repeated_chars(password):
    return re.search(r"(.)\1{2,}", password) is not None


# ==========================================
# SAVE HISTORY
# ==========================================
def save_history(password, score, level):
    with open(HISTORY_FILE, "a") as file:
        file.write(
            f"{datetime.now()} | "
            f"Score: {score} | "
            f"Level: {level}\n"
        )


# ==========================================
# PASSWORD ANALYZER
# ==========================================
def analyze_password(password):
    score = 0
    feedback = []

    length = len(password)

    if length >= 16:
        score += 25
    elif length >= 12:
        score += 20
    elif length >= 8:
        score += 10
    else:
        feedback.append("Password should be at least 8 characters long.")

    if re.search(r"[A-Z]", password):
        score += 15
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 15
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 15
    else:
        feedback.append("Add numbers.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 20
    else:
        feedback.append("Add special characters.")

    if password.lower() in COMMON_PASSWORDS:
        score -= 40
        feedback.append("Common password detected.")

    if has_sequential_pattern(password):
        score -= 15
        feedback.append("Sequential pattern detected.")

    if has_repeated_chars(password):
        score -= 10
        feedback.append("Repeated characters detected.")

    entropy = calculate_entropy(password)

    if entropy > 80:
        score += 10

    score = max(0, min(score, 100))

    if score < 30:
        level = "VERY WEAK"
        color = RED

    elif score < 50:
        level = "WEAK"
        color = RED

    elif score < 70:
        level = "MEDIUM"
        color = YELLOW

    elif score < 90:
        level = "STRONG"
        color = GREEN

    else:
        level = "VERY STRONG"
        color = CYAN

    return {
        "score": score,
        "level": level,
        "color": color,
        "entropy": entropy,
        "feedback": feedback
    }


# ==========================================
# DISPLAY RESULT
# ==========================================
def display_result(result):
    print("\n" + "=" * 50)

    print(
        f"Strength Score : "
        f"{result['color']}{result['score']}/100{RESET}"
    )

    print(
        f"Strength Level : "
        f"{result['color']}{result['level']}{RESET}"
    )

    print(f"Entropy        : {result['entropy']} bits")

    print("\nFeedback:")

    if result["feedback"]:
        for item in result["feedback"]:
            print(f" - {item}")
    else:
        print(" Excellent password!")

    print("=" * 50)


# ==========================================
# VIEW HISTORY
# ==========================================
def view_history():
    if not os.path.exists(HISTORY_FILE):
        print("\nNo history available.")
        return

    print("\nPASSWORD ANALYSIS HISTORY\n")

    with open(HISTORY_FILE, "r") as file:
        print(file.read())


# ==========================================
# MAIN MENU
# ==========================================
def menu():
    while True:
        print(f"""
{BLUE}
==========================================
      PASSWORD COMPLEXITY CHECKER
==========================================
1. Analyze Password
2. Generate Strong Password
3. View History
4. Exit
==========================================
{RESET}
""")

        choice = input("Enter choice: ")

        if choice == "1":
            password = input("\nEnter password: ")

            result = analyze_password(password)

            display_result(result)

            save_history(
                password,
                result["score"],
                result["level"]
            )

        elif choice == "2":
            try:
                length = int(
                    input("Password length (12-64): ")
                )

                if length < 12:
                    length = 12

                generated = generate_password(length)

                print(
                    f"\nGenerated Password:\n"
                    f"{GREEN}{generated}{RESET}"
                )

            except ValueError:
                print("Invalid length.")

        elif choice == "3":
            view_history()

        elif choice == "4":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice.")


# ==========================================
# START PROGRAM
# ==========================================
if __name__ == "__main__":
    menu()
