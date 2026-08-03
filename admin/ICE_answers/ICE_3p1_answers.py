# ICE 3.1
# Run with:
# python ./src/ch3/pt1/ICE_3p1.py

# ARCADE CHECK-IN PROGRAM


# 1. Ask the user for their name and age.
name = input("Enter your name: ")
age = input("Enter your age: ")


# 2. Convert age to an integer.
age = int(age)


# 3. Create and print these Boolean expressions:
# - Is the user at least 13?
# - Is the user younger than 18?

is_at_least_13 = age >= 13
is_under_18 = age < 18

print("At least 13:", is_at_least_13)
print("Under 18:", is_under_18)


# 4. Use an if statement.
# If the user is at least 13, print:
# You may play the teen-rated games.

if is_at_least_13:
    print("You may play the teen-rated games.")

# 5. Use an if-else statement.
# If the user is at least 18, print:
# You may enter without a parent.
#
# Otherwise, print:
# A parent must sign the permission form.

if age >= 18:
    print("You may enter without a parent.")
else:
    print("A parent must sign the permission form.")


# 6. Ask the user to enter the secret word.
secret_word = input("Enter the secret word: ")


# 7. Compare the entered word to "pixel".
# Remember that string comparisons are case-sensitive.
#
# If it matches, print:
# Bonus level unlocked!
#
# Otherwise, print:
# Incorrect secret word.

if secret_word == "pixel":
    print("Bonus level unlocked!")
else:
    print("Incorrect secret word.")


# 8. Print a final message using the user's name:
# Check-in complete for Dan.

print(f"Check-in complete for {name}.")