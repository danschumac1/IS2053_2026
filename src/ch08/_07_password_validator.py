# python ./src/ch8/_07_password_validator.py
# THIS SCRIPT COMBINES LOOPS, STRING METHODS, AND BOOLEAN FLAGS


MINIMUM_PASSWORD_LENGTH = 7


def password_is_valid(password):
    """Return True when the password meets all requirements."""
    has_uppercase = False
    has_lowercase = False
    has_digit = False

    for character in password:
        if character.isupper():
            has_uppercase = True

        if character.islower():
            has_lowercase = True

        if character.isdigit():
            has_digit = True

    correct_length = len(password) >= MINIMUM_PASSWORD_LENGTH

    return (
        correct_length
        and has_uppercase
        and has_lowercase
        and has_digit
    )


def display_requirements():
    """Display the password requirements."""
    print("Password requirements:")
    print(f"- At least {MINIMUM_PASSWORD_LENGTH} characters")
    print("- At least one uppercase letter")
    print("- At least one lowercase letter")
    print("- At least one digit")


def main():
    display_requirements()

    print()

    password = input("Enter a password: ")

    while not password_is_valid(password):
        print("That password is not valid.")
        password = input("Enter another password: ")

    print("That is a valid password.")


if __name__ == "__main__":
    main()
