# python ./src/ch06/_04_processing_numeric_data.py
# THIS SCRIPT WRITES AND PROCESSES NUMERIC DATA


def write_scores():
    """Ask the user for quiz scores and write them to a file."""
    number_of_scores = int(
        input("How many quiz scores do you want to enter? ")
    )

    with open("quiz_scores.txt", "w") as score_file:
        for score_number in range(1, number_of_scores + 1):
            score = float(
                input(f"Enter quiz score {score_number}: ")
            )

            # Files store text, so the number is written as a string.
            score_file.write(f"{score}\n")


def read_scores():
    """Read quiz scores and display summary statistics."""
    total = 0.0
    number_of_scores = 0

    print()
    print("Saved quiz scores:")

    with open("quiz_scores.txt", "r") as score_file:
        for line in score_file:
            # Values read from a text file are strings.
            score = float(line)

            print(f"{score:.1f}")

            total += score
            number_of_scores += 1

    if number_of_scores > 0:
        average = total / number_of_scores

        print()
        print(f"Number of scores: {number_of_scores}")
        print(f"Total points: {total:.1f}")
        print(f"Average score: {average:.1f}")
    else:
        print("No scores were found.")


def main():
    write_scores()
    read_scores()


if __name__ == "__main__":
    main()
