# python ./src/ch9/_05_set_basics.py
# THIS SCRIPT INTRODUCES SETS


def main():
    # A set stores unique values.
    names = [
        "Ana",
        "Ben",
        "Ana",
        "Carlos",
        "Ben",
        "Diana",
    ]

    unique_names = set(names)

    print("Original list:")
    print(names)

    print()

    print("Set of unique names:")
    print(unique_names)

    print()

    # Sets are unordered.
    # Do not depend on the order in which values are displayed.

    # Add one value.
    unique_names.add("Eli")

    # Adding a duplicate does nothing.
    unique_names.add("Ana")

    print("After add():")
    print(unique_names)

    print()

    # update() adds multiple values.
    unique_names.update(["Fatima", "Grace", "Ana"])

    print("After update():")
    print(unique_names)

    print()

    # discard() does not raise an error when the value is missing.
    unique_names.discard("Ben")
    unique_names.discard("Not Here")

    print("After discard():")
    print(unique_names)

    print()

    print("Number of unique names:", len(unique_names))
    print('"Carlos" in the set:', "Carlos" in unique_names)


if __name__ == "__main__":
    main()
