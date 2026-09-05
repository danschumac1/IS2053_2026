# python ./src/ch7/pt2/_04_two_dimensional_lists.py
# THIS SCRIPT INTRODUCES TWO-DIMENSIONAL LISTS


def display_score_table(score_table):
    """Display a two-dimensional list as rows and columns."""
    for student_scores in score_table:
        for score in student_scores:
            print(f"{score:4}", end="")

        print()


def calculate_student_averages(score_table):
    """Return one average for each row in a two-dimensional list."""
    averages = []

    for student_scores in score_table:
        average = sum(student_scores) / len(student_scores)
        averages.append(average)

    return averages


def add_bonus_to_every_score(score_table, bonus_points):
    """Modify every element in a two-dimensional list."""
    for row in range(len(score_table)):
        for column in range(len(score_table[row])):
            score_table[row][column] += bonus_points


def main():
    # Each inner list stores one student's scores.
    score_table = [
        [72, 88, 91],
        [95, 83, 89],
        [64, 70, 76],
    ]

    print("Original score table:")
    display_score_table(score_table)

    print()

    averages = calculate_student_averages(score_table)

    for student_number in range(len(averages)):
        print(
            f"Student {student_number + 1} average: "
            f"{averages[student_number]:.1f}"
        )

    print()

    add_bonus_to_every_score(score_table, 5)

    print("Score table after five bonus points:")
    display_score_table(score_table)


if __name__ == "__main__":
    main()
