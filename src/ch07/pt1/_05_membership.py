# python ./src/ch07/pt1/_05_membership.py
# THIS SCRIPT INTRODUCES in AND not in


def main():
    students = ["Diana", "Heidi", "Durga"]

    # in returns True when a value is found in a sequence.
    print('"Diana" in students:')
    print("Diana" in students)

    print()

    print('"Dan" in students:')
    print("Dan" in students)

    print()

    # not in returns True when a value is not found.
    print('"Dan" not in students:')
    print("Dan" not in students)

    print()

    # Membership expressions are often used in if statements.
    name = input("Enter a student name: ")

    if name in students:
        print(f"{name} is enrolled in the class.")
    else:
        print(f"{name} is not enrolled in the class.")

    print()

    # Another example with an ice cream shop.
    available_flavors = [
        "vanilla",
        "coffee",
        "chocolate",
        "raspberry",
    ]

    requested_flavor = input("Which flavor would you like? ")

    if requested_flavor not in available_flavors:
        print("Sorry, that flavor is not available.")
    else:
        print(f"One scoop of {requested_flavor} coming up!")


if __name__ == "__main__":
    main()
