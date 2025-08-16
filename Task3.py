# Password Generator
import random
import string

def generate_password(length=12):
    if length < 6:
        print("⚠️ Password length should be at least 6 characters for security.")
        return None

    # Character pools
    letters = string.ascii_letters   # a-z + A-Z
    digits = string.digits           # 0-9
    symbols = string.punctuation     # !@#$%^&* etc.

    all_chars = letters + digits + symbols

    # Ensure password has at least 1 letter, 1 digit, 1 symbol
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols),
    ]

    # Fill the rest with random characters
    password += [random.choice(all_chars) for _ in range(length - 3)]

    # Shuffle to avoid predictable pattern
    random.shuffle(password)

    return "".join(password)


def main():
    print("🔐 Strong Password Generator")
    try:
        length = int(input("Enter password length (default 12): ") or 12)
    except ValueError:
        length = 12
    
    password = generate_password(length)
    if password:
        print(f"\nYour secure password: {password}\n")


if __name__ == "__main__":
    main()
