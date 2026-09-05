# python ./src/ch7/pt2/_02_lists_with_functions.py
# THIS SCRIPT PASSES LISTS INTO FUNCTIONS AND RETURNS LISTS


def display_scores(scores):
    """Display every score in a list."""
    for score_number in range(len(scores)):
        print(f"Score {score_number + 1}: {scores[score_number]}")


def calculate_average(scores):
    """Return the average of a list of scores."""
    return sum(scores) / len(scores)


def get_passing_scores(scores):
    """Return a new list containing scores of 70 or higher."""
    passing_scores = []

    for score in scores:
        if score >= 70:
            passing_scores.append(score)

    return passing_scores


def add_bonus_points(scores, bonus_points):
    """Add bonus points to every score in the original list."""
    for index in range(len(scores)):
        scores[index] += bonus_points


def main():
    scores = [72, 88, 64, 91, 55]

    print("Original scores:")
    display_scores(scores)

    print()

    average = calculate_average(scores)
    print(f"Average: {average:.1f}")

    passing_scores = get_passing_scores(scores)
    print("Passing scores:", passing_scores)

    print()

    add_bonus_points(scores, 5)

    print("Scores after five bonus points:")
    display_scores(scores)


if __name__ == "__main__":
    main()
