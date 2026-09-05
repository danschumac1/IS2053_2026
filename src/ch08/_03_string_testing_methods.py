# python ./src/ch8/_03_string_testing_methods.py
# THIS SCRIPT INTRODUCES STRING TESTING METHODS


def describe_string(value):
    """Display several facts about a string."""
    print(f"Value: {value!r}")
    print("Alphanumeric:", value.isalnum())
    print("Alphabetic:", value.isalpha())
    print("Digits only:", value.isdigit())
    print("Lowercase:", value.islower())
    print("Uppercase:", value.isupper())
    print("Whitespace only:", value.isspace())


def main():
    values = [
        "Python",
        "PYTHON",
        "python3",
        "2053",
        "   ",
    ]

    for value in values:
        describe_string(value)
        print()

    # These methods are useful for validation.
    student_id = input("Enter a numeric student ID: ")

    if student_id.isdigit():
        print("Valid student ID.")
    else:
        print("Student ID must contain only digits.")


if __name__ == "__main__":
    main()
