import random
import string
WORDS = [
    "tiger", "cloud", "maple", "ember", "quartz", "harbor", "raven",
    "willow", "comet", "shadow", "granite", "violet", "canyon", "frost",
    "meadow", "coral", "thunder", "pebble", "orbit", "lantern"
]
def generate_password(length=12, use_symbols=True):
    chars = string.ascii_letters + string.digits
    string.digits
    if use_symbols:
        chars += "!@#$%^&*()-_=+?"
    return "".join(random.choice(chars) for _ in range(length))
def generate_passphrase(num_words=4):
    words = random.sample(WORDS, num_words)
    words.insert(random.randint(0, num_words), str(random.randint(10, 99)))
    return "-".join(words)
def check_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password) and any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1
    labels = {0: "Very Weak", 1: "Weak", 2: "Okay", 3: "Strong", 4: "Very Strong"}
    return score, labels[score]
def main():
    print("=== Password Generator & Strength Checker ===")
    print("1. Generate a random password")
    print("2. Generate a passphrase (unique feature)")
    print("3. Check my own password")
    choice = input("Choose 1, 2, or 3: ")
    if choice == "1":
        length = int(input("Enter password length (8-32):"))
    if length < 8:
        print("password length must be at least8.using 8.")
        length = 8
    elif length > 32:
        print("maximum length is 32 . using 32.")
        length = 32
        pwd = generate_password(length)
    elif choice == "2":
        pwd = generate_passphrase()
    else:
        pwd = input("Enter a password to check: ")
    score, label = check_strength(pwd)
    print(f"\nPassword: {pwd}")
    print(f"Strength: {label} ({score}/4)")
if __name__ == "__main__":
    main()
