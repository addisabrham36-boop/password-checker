import re

def password_strength(password):
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    score = 5 - sum([length_error, digit_error, uppercase_error, lowercase_error, symbol_error])

    if score == 5:
        strength = "Very Strong"
    elif 3 <= score < 5:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength

if __name__ == "__main__":
    pwd = input("Enter a password to check: ")
    print(f"Password Strength: {password_strength(pwd)}")
