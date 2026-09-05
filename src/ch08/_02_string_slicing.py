# python ./src/ch8/_02_string_slicing.py
# THIS SCRIPT INTRODUCES STRING SLICING


def main():
    full_name = "Patty Lynn Smith"

    # Slicing returns part of a string.
    # The ending index is not included.

    print("Full name:")
    print(full_name)

    print()

    print("First name:")
    print(full_name[:5])

    print()

    print("Middle name:")
    print(full_name[6:10])

    print()

    print("Last name:")
    print(full_name[11:])

    print()

    # Negative indexes count from the end.
    print("Last five characters:")
    print(full_name[-5:])

    print()

    # A third value controls the step.
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    print("Every second letter:")
    print(alphabet[::2])

    print()

    # A step of -1 reverses the string.
    print("Name backwards:")
    print(full_name[::-1])


if __name__ == "__main__":
    main()
