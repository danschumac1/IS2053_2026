# python ./src/ch06/_02_file_modes.py
# THIS SCRIPT INTRODUCES r, w, AND a FILE MODES


def main():
    # "w" means write.
    # It creates the file if it does not exist.
    # It ERASES the existing contents if the file already exists.

    with open("scores.txt", "w") as score_file:
        score_file.write("95\n")
        score_file.write("88\n")

    print("Created scores.txt with two scores.")

    print()

    # "a" means append.
    # It adds new data to the end without deleting existing data.

    with open("scores.txt", "a") as score_file:
        score_file.write("91\n")
        score_file.write("84\n")

    print("Appended two more scores.")

    print()

    # "r" means read.
    # The file must already exist.

    with open("scores.txt", "r") as score_file:
        contents = score_file.read()

    print("Current file contents:")
    print(contents)


if __name__ == "__main__":
    main()
