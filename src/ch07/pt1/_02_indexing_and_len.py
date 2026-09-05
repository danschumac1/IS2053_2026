# python ./src/ch07/pt1/_02_indexing_and_len.py
# THIS SCRIPT INTRODUCES INDEXING, NEGATIVE INDEXING, AND len()


def main():
    students = [
        "Paul",
        "Saul",
        "Monica",
        "Steve",
        "Anthony",
        "Tomas",
    ]

    # Indexes begin at 0.
    print("First student:", students[0])
    print("Second student:", students[1])
    print("Third student:", students[2])

    print()

    # Negative indexes count backward from the end.
    print("Last student:", students[-1])
    print("Second-to-last student:", students[-2])

    print()

    # len() returns the number of elements in a list.
    number_of_students = len(students)

    print("Number of students:", number_of_students)

    print()

    # The final positive index is always len(list) - 1.
    last_index = len(students) - 1

    print("Last index:", last_index)
    print("Student at the last index:", students[last_index])

    print()

    # We can use range() and len() together to visit indexes.
    for index in range(len(students)):
        print(f"Index {index}: {students[index]}")


if __name__ == "__main__":
    main()
