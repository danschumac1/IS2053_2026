# ICE 4.1
# Run with:
# python ./src/ch04/pt1/ICE_4p1.py


# ============================================================
# 1. FOR LOOP WITH range()
# ============================================================

# Use a for loop and range() to print the numbers 22 through 37 with a stride of 3.
#
# Expected output:
# 22
# 25
# 28
# 31
# 34
# 37

for number in ...:
    print(...)


# ============================================================
# 2. WHILE LOOP: DIVISIBLE BY 3
# ============================================================

# Ask the user to enter a whole number.
#
# Keep asking until the number is divisible by 3.
#
# If the number is not divisible by 3, print:
# "Try again."
#
# When the user enters a number divisible by 3, print:
# "You win!"
#
# HINT: Use the modulo operator, %.
# A number is divisible by 3 when:
# number % 3 == 0

number = int(input("Enter a number divisible by 3: "))

while ...:
    print("Try again.")
    number = ...

print("You win!")


# ============================================================
# 3. FIX THE INFINITE LOOP
# ============================================================

# The loop below is an infinite loop.
#
# 1. Leave the broken loop commented out.
# 2. Identify why it never stops.
# 3. Copy and paste it below the broken version.
# 4. Fix the copied version.
# 5. Add a comment explaining what you changed.

# BROKEN LOOP — LEAVE THIS COMMENTED OUT

# count = 1
#
# while count <= 5:
#     print(count)
#     count -= 1


# Copy the loop below this line and fix it.

# Explain what was wrong with the above:
# ... <- WRITE ON THIS COMMENT LINE.


count = ...

while ...:
    print(...)
    ...