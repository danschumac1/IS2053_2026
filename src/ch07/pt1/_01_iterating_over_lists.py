# python ./src/ch07/pt1/_01_iterating_over_lists.py
# THIS SCRIPT INTRODUCES ITERATING OVER LISTS


def main():
    students = ["Ana", "Ben", "Carlos", "Diana"]

    # A for loop can visit every element in a list.
    for student in students:
        print(f"Hello, {student}!")

    print()

    # The target variable stores one element at a time.
    ice_cream_flavors = [
        "vanilla",
        "strawberry",
        "chocolate",
    ]

    for flavor in ice_cream_flavors:
        print(f"We sell {flavor} ice cream.")

    print()

    # We can also process numeric values in a list.
    quiz_scores = [82, 91, 76, 88]

    for score in quiz_scores:
        print(f"Quiz score: {score}")


if __name__ == "__main__":
    main()
