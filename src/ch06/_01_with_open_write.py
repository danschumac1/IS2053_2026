# python ./src/ch06/_01_with_open_write.py
# THIS SCRIPT INTRODUCES with open()


def main():
    # Best practice:
    # with open() automatically closes the file
    # when the indented block finishes.

    with open("scores.txt", "w") as score_file:
        score_file.write("95\n")
        score_file.write("88\n")
        score_file.write("91\n")

    print("Scores were written to scores.txt.")
    print("The file was closed automatically.")

    print()

    # The file is also closed if an exception occurs.
    #
    # Uncomment the following example to test it.

    # with open("safe_scores.txt", "w") as score_file:
    #     score_file.write("100\n")
    #
    #     number = int("not a number")


if __name__ == "__main__":
    main()
