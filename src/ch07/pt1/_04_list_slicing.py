# python ./src/ch07/pt1/_04_list_slicing.py
# THIS SCRIPT INTRODUCES LIST SLICING


def main():
    students = [
        "Ana",
        "Ben",
        "Carlos",
        "Diana",
        "Eli",
        "Fatima",
        "Grace",
        "Henry",
    ]

    # Indexing returns one element.
    print("students[1]:")
    print(students[1])

    print()

    # Slicing returns multiple elements in a new list.
    # The ending index is not included.
    print("students[1:4]:")
    print(students[1:4])

    print()

    # Leaving out the starting index means start at the beginning.
    print("students[:3]:")
    print(students[:3])

    print()

    # Leaving out the ending index means continue to the end.
    print("students[4:]:")
    print(students[4:])

    print()

    # A negative index can be used in a slice.
    print("students[-3:]:")
    print(students[-3:])

    print()

    # A third number controls the step.
    print("students[::2]:")
    print(students[::2])

    print()

    # A step of -1 reverses the list.
    print("students[::-1]:")
    print(students[::-1])


if __name__ == "__main__":
    main()
