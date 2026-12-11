
import secrets
import string


def generate_password(
    length=16,
    use_uppercase=True,
    use_lowercase=True,
    use_digits=True,
    use_symbols=True
):
    if length < 8:
        raise ValueError("Password length must be at least 8.")

    characters = ""

    if use_uppercase:
        characters += string.ascii_uppercase

    if use_lowercase:
        characters += string.ascii_lowercase

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += "!@#$%^&*()-_=+"

    if not characters:
        raise ValueError("Select at least one character type.")

    password = ''.join(
        secrets.choice(characters)
        for _ in range(length)
    )

    return password


def main():
    print("=" * 40)
    print("       SECURE PASSWORD GENERATOR")
    print("=" * 40)

    try:
        length = int(input("Enter password length: "))

        password = generate_password(length)

        print("\nGenerated Password:", password)
        print("Password Length:", len(password))

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
