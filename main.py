import random
import string

print("Password Generator")

try:
    length = int(input("Enter password length: "))

    characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        string.punctuation
    )

    password = ''.join(random.choice(characters) for _ in range(length))

    print("Generated Password:", password)

except ValueError:
    print("Please enter a valid number!")