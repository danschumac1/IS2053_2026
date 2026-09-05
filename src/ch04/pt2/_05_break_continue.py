# python ./src/ch04/pt2/_05_break_continue.py
# THIS SCRIPT INTRODUCES break AND continue

# break ends the entire loop immediately.

for number in range(1, 11):
    if number == 6:
        print("Stopping the loop.")
        break

    print(number)

print("The break example is finished.")


print()


# continue skips the rest of the current iteration.
# The loop then begins its next iteration.

for number in range(1, 11):
    if number % 3 == 0:
        continue

    print(number)

print("The continue example is finished.")


print()


# In a nested loop, break only exits the loop
# that directly contains it.

for row in range(1, 4):
    for column in range(1, 6):
        if column == 4:
            break

        print(f"Row {row}, column {column}")

    print(f"Finished row {row}")