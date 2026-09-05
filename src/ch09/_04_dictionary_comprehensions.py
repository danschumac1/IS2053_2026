# python ./src/ch9/_04_dictionary_comprehensions.py
# THIS SCRIPT INTRODUCES DICTIONARY COMPREHENSIONS


def main():
    numbers = [1, 2, 3, 4, 5]

    # Traditional loop:
    squares = {}

    for number in numbers:
        squares[number] = number ** 2

    print("Squares with a loop:")
    print(squares)

    print()

    # Dictionary comprehension:
    squares = {
        number: number ** 2
        for number in numbers
    }

    print("Squares with a dictionary comprehension:")
    print(squares)

    print()

    quiz_scores = {
        "Ana": 92,
        "Ben": 64,
        "Carlos": 88,
        "Diana": 55,
    }

    # Add an if clause to filter elements.
    passing_scores = {
        student: score
        for student, score in quiz_scores.items()
        if score >= 70
    }

    print("Passing scores:")
    print(passing_scores)

    print()

    # Transform the values in a new dictionary.
    curved_scores = {
        student: score + 5
        for student, score in quiz_scores.items()
    }

    print("Curved scores:")
    print(curved_scores)


if __name__ == "__main__":
    main()
