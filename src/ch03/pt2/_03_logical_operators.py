# python ./src/ch03/pt2/_03_logical_operators.py
# THIS SCRIPT INTRODUCES and, or, AND not

age = int(input("Enter your age: "))
has_ticket = input("Do you have a ticket? Enter yes or no: ")

# and requires both conditions to be true.
if age >= 18 and has_ticket == "yes":
    print("You may enter.")
else:
    print("You do not meet all entry requirements.")


# or requires at least one condition to be true.
is_student = input("Are you a student? Enter yes or no: ")
is_senior = input("Are you 65 or older? Enter yes or no: ")

if is_student == "yes" or is_senior == "yes":
    print("You qualify for a discount.")
else:
    print("Regular price applies.")


# not reverses a Boolean value.
account_locked = False

if not account_locked:
    print("The account is available.")

# print(True and True)
# print(True and False)

# print(True or False)
# print(False or False)

# print(not True)
# print(not False)