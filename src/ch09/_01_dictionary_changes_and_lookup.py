# python ./src/ch9/_01_dictionary_changes_and_lookup.py
# THIS SCRIPT ADDS, CHANGES, DELETES, AND SAFELY LOOKS UP VALUES


def main():
    birthdays = {}

    # Add new key-value pairs.
    birthdays["Ana"] = "March 14"
    birthdays["Ben"] = "July 2"
    birthdays["Carlos"] = "November 9"

    print("Starting birthdays:")
    print(birthdays)

    print()

    # in and not in test whether a KEY exists.
    name = input("Enter a name to look up: ")

    if name in birthdays:
        print(f"{name}'s birthday is {birthdays[name]}.")
    else:
        print(f"{name} was not found.")

    print()

    # get() safely retrieves a value.
    # It returns the default value when the key is missing.
    name = input("Enter another name to look up: ")

    birthday = birthdays.get(name, "Birthday not found")
    print(birthday)

    print()

    # Add or update an entry.
    birthdays["Ben"] = "July 3"
    birthdays["Diana"] = "January 20"

    print("After adding and updating:")
    print(birthdays)

    print()

    # Delete an entry only after checking that it exists.
    if "Ana" in birthdays:
        del birthdays["Ana"]

    print("After deleting Ana:")
    print(birthdays)


if __name__ == "__main__":
    main()
