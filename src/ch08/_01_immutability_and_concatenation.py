# python ./src/ch8/_01_immutability_and_concatenation.py
# THIS SCRIPT INTRODUCES STRING IMMUTABILITY


def main():
    first_name = "Carmen"
    last_name = "Brown"

    # Concatenation combines strings.
    full_name = first_name + " " + last_name

    print("Full name:", full_name)

    print()

    # Strings are immutable.
    # This means individual characters cannot be changed.

    nickname = "Bill"

    print("Original nickname:", nickname)

    # This would cause an error:
    # nickname[0] = "J"

    # Instead, create a new string.
    nickname = "J" + nickname[1:]

    print("Updated nickname:", nickname)

    print()

    # The repetition operator repeats a string.
    divider = "-" * 30

    print(divider)
    print("Account created")
    print(divider)


if __name__ == "__main__":
    main()
