# python ./src/ch04/pt2/_04_nested_loops.py
# THIS SCRIPT INTRODUCES NESTED LOOPS

# A nested loop is a loop inside another loop.
#
# The outer loop controls the rows.
# The inner loop completes all of its iterations
# for each outer-loop iteration.

for row in range(1, 4):
    print(f"Beginning row {row}")

    for column in range(1, 5):
        print(f"  Row {row}, column {column}")


print()


# Nested loops can print rectangular patterns.

number_of_rows = 4
number_of_columns = 6

for row in range(number_of_rows):
    for column in range(number_of_columns):
        print("*", end="")

    print()


print()


# The inner loop can depend on the current outer-loop value.

for row in range(1, 6):
    for star in range(row):
        print("*", end="")

    print()