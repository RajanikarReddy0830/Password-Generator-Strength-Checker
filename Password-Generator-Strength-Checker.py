import random
import string
import re

def generate_password(length, use_upper=True, use_digits=True, use_special=True):
    chars = string.ascii_lowercase
    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_special:
        chars += string.punctuation

    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def check_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if re.search(r'[A-Z]', password):
        score += 1
    if re.search(r'[a-z]', password):
        score += 1
    if re.search(r'\d', password):
        score += 1
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1

    strength = {
        5: "Very Strong 💪",
        4: "Strong 👍",
        3: "Moderate ⚖️",
        2: "Weak ⚠️",
        1: "Very Weak ❌",
        0: "Useless 🙃"
    }
    return strength.get(score, "Unknown")

if __name__ == "__main__":
    print("🔐 Password Generator + Strength Checker 🔍")

    try:
        length = int(input("Enter desired password length (minimum 4): "))
        if length < 4:
            print("❌ Password length should be at least 4 characters.")
        else:
            password = generate_password(length)
            print("\n✅ Generated Password:", password)
            print("🔎 Strength:", check_strength(password))
    except ValueError:
        print("❌ Please enter a valid number.")
