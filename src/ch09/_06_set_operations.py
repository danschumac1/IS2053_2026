# python ./src/ch9/_06_set_operations.py
# THIS SCRIPT INTRODUCES COMMON SET OPERATIONS


def main():
    python_students = {
        "Ana",
        "Ben",
        "Carlos",
        "Diana",
    }

    database_students = {
        "Carlos",
        "Diana",
        "Eli",
        "Fatima",
    }

    print("Python students:")
    print(python_students)

    print()

    print("Database students:")
    print(database_students)

    print()

    # Union: everyone in either group.
    all_students = python_students | database_students

    print("Union: students in either course")
    print(all_students)

    print()

    # Intersection: students in both groups.
    both_courses = python_students & database_students

    print("Intersection: students in both courses")
    print(both_courses)

    print()

    # Difference: students in the first set but not the second.
    python_only = python_students - database_students

    print("Difference: Python only")
    print(python_only)

    print()

    # Symmetric difference: students in one course, but not both.
    exactly_one_course = python_students ^ database_students

    print("Symmetric difference: exactly one course")
    print(exactly_one_course)


if __name__ == "__main__":
    main()
