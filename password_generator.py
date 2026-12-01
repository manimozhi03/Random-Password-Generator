
import random
import string

print("===== RANDOM PASSWORD GENERATOR =====")

while True:
    try:
        length = int(input("\nEnter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8!")
            continue

        print("\nChoose character types:")
        print("1. Uppercase Letters")
        print("2. Lowercase Letters")
        print("3. Numbers")
        print("4. Symbols")

        choices = input("Enter choices (example: 1234): ")

        if len(set(choices)) < 2 or any(c not in "1234" for c in choices):
            print("Please select at least 2 valid types!")
            continue

        characters = ""

        if "1" in choices:
            characters += string.ascii_uppercase

        if "2" in choices:
            characters += string.ascii_lowercase

        if "3" in choices:
            characters += string.digits

        if "4" in choices:
            characters += string.punctuation

        # Generate password
        password = ''.join(
            random.choice(characters) for _ in range(length)
        )

        print("\nGenerated Password:", password)

        again = input("\nGenerate another password? (yes/no): ")

        if again.lower() != "yes":
            print("Thank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number!")
