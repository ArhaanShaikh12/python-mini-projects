
import string
import secrets


def generate_password(length):
    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    # Ensure at least one character from each category
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    # Fill the remaining positions
    for _ in range(length - 4):
        password.append(secrets.choice(characters))

    # Shuffle the password
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def main():
    print("=" * 35)
    print("       PASSWORD GENERATOR")
    print("=" * 35)

    while True:
        try:
            length = int(input("\nEnter password length (8-64): "))

            if length < 8 or length > 64:
                print("Please enter a length between 8 and 64.")
                continue

            password = generate_password(length)

            print("\nYour generated password:")
            print(password)
            break

        except ValueError:
            print("Invalid input! Please enter a whole number.")


if __name__ == "__main__":
    main()
