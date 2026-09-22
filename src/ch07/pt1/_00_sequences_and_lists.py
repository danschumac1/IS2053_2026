# python ./src/ch07/pt1/_00_sequences_and_lists.py
# THIS SCRIPT INTRODUCES SEQUENCES AND LISTS


def main():
    # A sequence stores multiple items, one after another.
    # A list is one type of sequence.

    names = ["Dan", "Paige", "Louisa"]

    print("Names:")
    print(names)

    print()

    # Lists can store different types of data.
    dog_info = ["Louisa", 35, "border collie"]

    print("Dog information:")
    print(dog_info)

    print()

    # Each item in a list is called an element.
    favorite_flavors = [
        "vanilla",
        "strawberry",
        "chocolate",
    ]

    print("Favorite ice cream flavors:")
    print(favorite_flavors)


if __name__ == "__main__":
    main()
