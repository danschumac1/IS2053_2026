# python ./src/ch06/_06_file_exceptions.py
# THIS SCRIPT HANDLES COMMON FILE EXCEPTIONS


def display_score_report(filename):
    """Read a score file and display its total and average."""
    total = 0.0
    number_of_scores = 0

    try:
        with open(filename, "r") as score_file:
            for line in score_file:
                score = float(line)

                total += score
                number_of_scores += 1

    except FileNotFoundError:
        print(f"The file {filename} does not exist.")

    except ValueError:
        print(f"The file {filename} contains invalid score data.")

    else:
        # else runs only when no exception occurs.
        if number_of_scores > 0:
            average = total / number_of_scores

            print(f"Number of scores: {number_of_scores}")
            print(f"Total points: {total:.1f}")
            print(f"Average score: {average:.1f}")
        else:
            print("The file is empty.")


def main():
    filename = input("Enter the score filename: ")

    display_score_report(filename)


if __name__ == "__main__":
    main()
