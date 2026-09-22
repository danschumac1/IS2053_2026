# python ./src/ch9/_00_dictionary_basics.py
# THIS SCRIPT INTRODUCES DICTIONARIES


def main():
    # A dictionary stores key-value pairs.
    phonebook = {
        "Chris": "555-1111",
        "Katie": "555-2222",
        "Joanne": "555-3333",
    }

    print("Complete dictionary:")
    print(phonebook)

    print()

    # Use a key to retrieve its associated value.
    print("Chris's phone number:")
    print(phonebook["Chris"])

    print()

    # Keys must be unique.
    # Assigning a new value to an existing key replaces the old value.
    phonebook["Chris"] = "555-4444"

    print("Updated phonebook:")
    print(phonebook)

    print()

    # A missing key causes a KeyError.
    # Uncomment the following line to test it.
    # print(phonebook["Dan"])


if __name__ == "__main__":
    main()
