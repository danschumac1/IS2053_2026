# python ./src/ch04/pt2/_00_running_totals.py
# THIS SCRIPT INTRODUCES RUNNING TOTALS

# A running total is a sum that changes during each loop iteration.
# The variable that stores the running total is called an accumulator.

total_points = 0

for quiz_number in range(1, 5):
    score = int(input(f"Enter the score for quiz {quiz_number}: "))

    total_points = total_points + score

    print(f"Running total: {total_points}")

print(f"Final total: {total_points}")


print()


# A running total can also be used with decimal values.

total_sales = 0.0

for day in range(1, 4):
    sales = float(input(f"Enter sales for day {day}: $"))
    total_sales = total_sales + sales

print(f"Total sales: ${total_sales:.2f}")