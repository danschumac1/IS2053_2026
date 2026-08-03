# ICE 4.2
# Run with:
# python ./admin/ICE_answers/ICE_4p2_answers.py


# ============================================================
# 1. RUNNING TOTAL
# ============================================================

# A student completed four practice quizzes.
#
# Ask the user to enter the score for each quiz.
# Add each score to a running total.
# After the loop, display the total number of points earned.
#
# HINT:
# 1. Create an accumulator named total_points before the loop.
# 2. Initialize it to 0.
# 3. Use += inside the loop.

total_points = 0

for quiz_number in range(4):
    score = int(input(f"Enter the score for quiz {quiz_number}: "))
    total_points += score

print(f"Total points earned: {total_points}")


# ============================================================
# 2. SENTINEL AND INPUT VALIDATION
# ============================================================

# Ask the user to enter donation amounts.
#
# The sentinel value is -1.
# Keep accepting donations until the user enters -1.
#
# A valid donation must be $0 or greater.
# If the user enters a value below -1, print:
# "Donation cannot be negative."
# Then ask for that donation again.
#
# Do not add the sentinel value to the total.
#
# At the end, print the total amount donated.
#
# Example:
# Enter a donation, or -1 to finish: 25
# Enter a donation, or -1 to finish: -8
# Donation cannot be negative.
# Enter a donation, or -1 to finish: 10
# Enter a donation, or -1 to finish: -1
# Total donated: $35.00

total_donated = 0.0

donation = float(input("Enter a donation, or -1 to finish: "))

while donation != -1:
    while donation <0:
        print("Donation cannot be negative.")
        donation = float(input("Enter a donation, or -1 to finish: "))

    
    total_donated += donation

    donation = float(input("Enter a donation, or -1 to finish: "))


print(f"Total donated: ${total_donated:.2f}")


# ============================================================
# 3. NESTED LOOPS
# ============================================================

# Use nested loops to print the following pattern:
# *****
# ****
# ***
# **
# *

# HINT:
# The outer loop controls the rows.
# The inner loop controls how many stars appear on each row.
# Use print("*", end="") inside the inner loop.
# Use print() after the inner loop to move to the next line.

for row in range(5, 0, -1):
    for star in range("*"):
        print(star, end="")
    print()


print()
# ============================================================
# 4. break AND continue
# ============================================================

# Print the numbers 1 through 20, with these rules:

# 1. Skip numbers divisible by 4.
#    HINT: Use continue. 

# 2. Stop the loop completely when number reaches 17.
#    HINT: Use break.

# Expected output:
# 1
# 2
# 3
# 5
# 6
# 7
# 9
# 10
# 11
# 13
# 14
# 15

for number in range(20): # leave range(20)
    if number % 4 == 0:
        continue

    if number == 17:
        break

    print(number)