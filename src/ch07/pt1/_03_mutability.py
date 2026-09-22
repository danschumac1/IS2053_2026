# python ./src/ch07/pt1/_03_mutability.py
# THIS SCRIPT INTRODUCES LIST MUTABILITY


def main():
    ice_cream_flavors = [
        "vanilla",
        "strawberry",
        "chocolate",
        "raspberry",
    ]

    print("Original flavors:")
    print(ice_cream_flavors)

    print()

    # Lists are mutable.
    # This means their elements can be changed.
    ice_cream_flavors[1] = "coffee"

    print("After replacing strawberry with coffee:")
    print(ice_cream_flavors)

    print()

    # We can update a numeric list in the same way.
    quiz_scores = [72, 84, 91]

    print("Original quiz scores:")
    print(quiz_scores)

    quiz_scores[0] = 82

    print("After correcting the first score:")
    print(quiz_scores)

    print()

    # Indexes can also be used inside a loop to modify a list.
    for index in range(len(quiz_scores)):
        quiz_scores[index] += 5

    print("After adding five bonus points:")
    print(quiz_scores)


if __name__ == "__main__":
    main()
