import random
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

new_password = generate_password()
print(f"Generated Password: {new_password}")
import random
import string

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

new_password = generate_password()
print(f"Generated Password: {new_password}")

is_strong = len(new_password) >= 12 and any(c.isdigit() for c in new_password)
print(f"Meets basic strength criteria: {is_strong}")
with open("password.txt", "w") as file:
    file.write(new_password)
print("Saved to password.txt")

with open("password.txt", "r") as file:
    saved_password = file.read()
print(f"Verified saved password ({len(saved_password)} chars): {saved_password}")


