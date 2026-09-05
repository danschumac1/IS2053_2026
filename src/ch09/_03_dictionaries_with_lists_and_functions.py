# python ./src/ch9/_03_dictionaries_with_lists_and_functions.py
# THIS SCRIPT USES LISTS AS DICTIONARY VALUES


def calculate_average(scores):
    """Return the average of a list of scores."""
    return sum(scores) / len(scores)


def display_gradebook(gradebook):
    """Display each student and their average score."""
    for student, scores in gradebook.items():
        average = calculate_average(scores)

        print(
            f"{student}: "
            f"{scores} | "
            f"Average: {average:.1f}"
        )


def add_score(gradebook, student, score):
    """Add a score to an existing student or create a new student."""
    if student in gradebook:
        gradebook[student].append(score)
    else:
        gradebook[student] = [score]


def main():
    gradebook = {
        "Ana": [92, 88, 95],
        "Ben": [84, 79, 90],
        "Carlos": [88, 91, 86],
    }

    print("Original gradebook:")
    display_gradebook(gradebook)

    print()

    add_score(gradebook, "Ana", 100)
    add_score(gradebook, "Diana", 94)

    print("Updated gradebook:")
    display_gradebook(gradebook)


if __name__ == "__main__":
    main()
