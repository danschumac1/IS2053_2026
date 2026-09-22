# python ./src/ch9/_02_dictionary_loops_and_methods.py
# THIS SCRIPT ITERATES THROUGH DICTIONARIES


def main():
    quiz_scores = {
        "Ana": 92,
        "Ben": 84,
        "Carlos": 88,
        "Diana": 95,
    }

    # Iterating directly over a dictionary gives its keys.
    print("Keys:")
    for student in quiz_scores:
        print(student)

    print()

    # Use each key to retrieve its associated value.
    print("Students and scores:")
    for student in quiz_scores:
        print(f"{student}: {quiz_scores[student]}")

    print()

    # keys() returns the keys.
    print("Using keys():")
    for student in quiz_scores.keys():
        print(student)

    print()

    # values() returns the values.
    print("Using values():")
    for score in quiz_scores.values():
        print(score)

    print()

    # items() returns each key-value pair.
    print("Using items():")
    for student, score in quiz_scores.items():
        print(f"{student}: {score}")

    print()

    print("Number of students:", len(quiz_scores))
    print("Class average:", sum(quiz_scores.values()) / len(quiz_scores))


if __name__ == "__main__":
    main()
