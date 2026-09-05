# python ./src/ch06/_03_reading_files.py
# THIS SCRIPT INTRODUCES read(), readline(), AND FILE LOOPS


def main():
    # Create a file for the examples.

    with open("students.txt", "w") as student_file:
        student_file.write("Ana\n")
        student_file.write("Ben\n")
        student_file.write("Carlos\n")
        student_file.write("Diana\n")

    print("Using read():")
    print()

    # read() returns the entire file as one string.

    with open("students.txt", "r") as student_file:
        contents = student_file.read()

    print(contents)

    print("Using readline():")
    print()

    # readline() returns one line at a time.

    with open("students.txt", "r") as student_file:
        first_student = student_file.readline()
        second_student = student_file.readline()

    print(first_student.rstrip())
    print(second_student.rstrip())

    print()
    print("Using a for loop:")
    print()

    # This is usually the easiest way to process every line.
    # The loop stops automatically at the end of the file.

    with open("students.txt", "r") as student_file:
        for student in student_file:
            student = student.rstrip()
            print(f"Hello, {student}!")


if __name__ == "__main__":
    main()
