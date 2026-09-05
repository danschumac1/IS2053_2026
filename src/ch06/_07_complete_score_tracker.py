# python ./src/ch06/_07_complete_score_tracker.py
# THIS SCRIPT COMBINES FILES, LOOPS, FUNCTIONS, AND EXCEPTIONS


SCORE_FILENAME = "quiz_scores.txt"


def add_score(filename):
    """Append one score to the score file."""
    try:
        score = float(input("Enter a quiz score: "))

        with open(filename, "a") as score_file:
            score_file.write(f"{score}\n")

        print("Score saved.")

    except ValueError:
        print("The score must be a number.")


def display_scores(filename):
    """Display all saved scores and summary statistics."""
    total = 0.0
    number_of_scores = 0

    try:
        with open(filename, "r") as score_file:
            print()
            print("Saved scores:")

            for line in score_file:
                score = float(line)

                print(f"{score:.1f}")

                total += score
                number_of_scores += 1

    except FileNotFoundError:
        print("No score file exists yet.")

    except ValueError:
        print("The score file contains invalid data.")

    else:
        if number_of_scores > 0:
            average = total / number_of_scores

            print()
            print(f"Number of scores: {number_of_scores}")
            print(f"Total points: {total:.1f}")
            print(f"Average score: {average:.1f}")
        else:
            print("No scores have been saved.")


def main():
    print("Quiz Score Tracker")
    print("1. Add a score")
    print("2. Display score report")

    choice = input("Choose an option: ")

    if choice == "1":
        add_score(SCORE_FILENAME)
    elif choice == "2":
        display_scores(SCORE_FILENAME)
    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()
