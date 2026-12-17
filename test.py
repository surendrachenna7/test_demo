import random
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

length = int(input("Enter password length: "))
count = int(input("How many passwords to generate? "))

passwords = [generate_password(length) for _ in range(count)]

with open("passwords.txt", "w") as file:
    for pwd in passwords:
        is_strong = len(pwd) >= 12 and any(c.isdigit() for c in pwd)
        print(f"{pwd} | Strong: {is_strong}")
        file.write(pwd + "\n")

print(f"Saved {count} passwords to passwords.txt")
