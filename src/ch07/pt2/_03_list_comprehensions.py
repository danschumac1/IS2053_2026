# python ./src/ch7/pt2/_03_list_comprehensions.py
# THIS SCRIPT INTRODUCES LIST COMPREHENSIONS


def main():
    scores = [72, 88, 64, 91, 55]

    # Traditional loop:
    passing_scores = []

    for score in scores:
        if score >= 70:
            passing_scores.append(score)

    print("Passing scores with a loop:")
    print(passing_scores)

    print()

    # List comprehension:
    passing_scores = [score for score in scores if score >= 70]

    print("Passing scores with a list comprehension:")
    print(passing_scores)

    print()

    # A list comprehension can transform every element.
    bonus_scores = [score + 5 for score in scores]

    print("Scores after five bonus points:")
    print(bonus_scores)

    print()

    # A list comprehension can transform and filter.
    curved_passing_scores = [
        score + 5
        for score in scores
        if score + 5 >= 70
    ]

    print("Passing scores after the curve:")
    print(curved_passing_scores)


if __name__ == "__main__":
    main()
