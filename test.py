import secrets
import string
from datetime import datetime

def generate_password(length=12, use_symbols=True):
    pool = string.ascii_letters + string.digits
    if use_symbols:
        pool += "!@#$%^&*()-_=+[]{}"
    return ''.join(secrets.choice(pool) for _ in range(length))

def evaluate_strength(password):
    score = 0
    if len(password) >= 12:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()-_=+[]{}" for c in password):
        score += 1
    levels = ["Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong"]
    return levels[score]

def main():
    print("--- Secure Password Generator ---")
    try:
        length = int(input("Enter password length (minimum 6): "))
        if length < 6:
            print("Length too short. Defaulting to 12.")
            length = 12
        count = int(input("How many passwords to generate? "))
        symbol_choice = input("Include symbols? (y/n): ").strip().lower()
        use_symbols = symbol_choice != 'n'
    except ValueError:
        print("Invalid input detected. Using default settings.")
        length, count, use_symbols = 12, 3, True

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("passwords_log.txt", "a") as file:
        file.write(f"\n--- Batch generated at {timestamp} ---\n")
        for i in range(1, count + 1):
            pwd = generate_password(length, use_symbols)
            strength = evaluate_strength(pwd)
            print(f"{i}. {pwd} [{strength}]")
            file.write(f"{pwd} ({strength})\n")
    print("All passwords appended to passwords_log.txt")

if __name__ == "__main__":
    main()
