# python ./src/ch8/_00_strings_as_sequences.py
# THIS SCRIPT REVIEWS STRINGS AS SEQUENCES


def main():
    name = "Juliet"

    # A string is a sequence of characters.
    print("The complete string:")
    print(name)

    print()

    # We can iterate over one character at a time.
    print("Each character:")
    for character in name:
        print(character)

    print()

    # Strings use indexes just like lists.
    print("First character:", name[0])
    print("Third character:", name[2])
    print("Last character:", name[-1])

    print()

    # len() returns the number of characters.
    print("Number of characters:", len(name))

    print()

    # range() and len() let us work with indexes.
    for index in range(len(name)):
        print(f"Index {index}: {name[index]}")


if __name__ == "__main__":
    main()
