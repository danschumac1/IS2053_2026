# python ./src/ch06/_00_manual_open_close.py
# THIS SCRIPT BRIEFLY SHOWS MANUAL open() AND close()


def main():
    # The traditional pattern has three steps:
    # 1. Open the file.
    # 2. Work with the file.
    # 3. Close the file.

    score_file = open("scores.txt", "w")

    score_file.write("95\n")
    score_file.write("88\n")
    score_file.write("91\n")

    score_file.close()

    print("Scores were written to scores.txt.")

    print()

    # The problem:
    # If the program stops before close() runs,
    # the file might not be closed correctly.
    #
    # Uncomment the following example to see the problem.

    # broken_file = open("broken_scores.txt", "w")
    # broken_file.write("100\n")
    #
    # number = int("not a number")  # Causes a ValueError
    #
    # broken_file.close()  # This line is never reached.


if __name__ == "__main__":
    main()
