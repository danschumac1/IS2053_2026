# ICE 3.2
# Run with:
# python ./src/ch03/pt2/ICE_3p2.py

# CONCERT ENTRY AND TICKET PROGRAM


# 1. Ask the user for:
# - age
# - whether they have a ticket ("yes" or "no")
# - whether they are a student ("yes" or "no")

age = ...
has_ticket = ...
is_student = ...


# 2. Convert age to an integer.
age = ...


# 3. Create a Boolean variable that stores whether
# the user is an adult.

is_adult = ...


# 4. Use a nested decision.
# If the user is an adult:
#     If they have a ticket, print:
#     "Adult entry approved."
#     Otherwise, print:
#     "You need a ticket."
# Otherwise, print:
# "A parent or guardian is required."

if ...:
    if ...:
        print(...)
    else:
        print(...)
else:
    print(...)


# 5. Use if-elif-else to determine the ticket price.
#
# Under 5: free
# Ages 5 through 12: $8
# Ages 13 through 17: $12
# Ages 18 through 64: $18
# Age 65 or older: $10

if ...:
    ticket_price = ...
elif ...:
    ticket_price = ...
elif ...:
    ticket_price = ...
elif ...:
    ticket_price = ...
else:
    ticket_price = ...


# 6. Use logical operators.
# If the user is a student OR age 65 or older,
# apply a $2 discount.

if ...:
    ticket_price = ...


# 7. Check for an invalid age.
# A valid age must be between 0 and 120.
#
# Print:
# "Invalid age."
#
# Otherwise, print the ticket price.

if ...:
    print(...)
else:
    print(f"Ticket price: ${ticket_price:.2f}")


# 8. Use a conditional expression.
# Store either "Adult" or "Minor" in age_group.

age_group = ...


# 9. Print the Boolean variable and age group.

print("Adult:", ...)
print("Age group:", ...)