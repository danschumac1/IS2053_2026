# ICE 3.2
# Run with:
# python ./src/ch3/pt2/ICE_3p2.py

# CONCERT ENTRY AND TICKET PROGRAM

# 1. Ask the user for:
# - age
# - whether they have a ticket ("yes" or "no")
# - whether they are a student ("yes" or "no")

age = input("Enter your age: ")
has_ticket = input("Do you have a ticket? (yes/no): ")
is_student = input("Are you a student? (yes/no): ")


# 2. Convert age to an integer.
age = int(age)


# 3. Check whether the age is valid before continuing.
if age < 0 or age > 120:
    print("Invalid age.")

else:
    # 4. Create a Boolean variable that stores whether
    # the user is an adult.
    is_adult = age >= 18


    # 5. Use a nested decision.
    if is_adult:
        if has_ticket == "yes":
            print("Adult entry approved.")
        else:
            print("You need a ticket.")
    else:
        print("A parent or guardian is required.")


    # 6. Use if-elif-else to determine the ticket price.
    if age < 5:
        ticket_price = 0
    elif age <= 12:
        ticket_price = 8
    elif age <= 17:
        ticket_price = 12
    elif age <= 64:
        ticket_price = 18
    else:
        ticket_price = 10


    # 7. Apply a discount only to paid tickets.
    if ticket_price > 0 and (is_student == "yes" or age >= 65):
        ticket_price -= 2


    # 8. Print the ticket price.
    print(f"Ticket price: ${ticket_price:.2f}")


    # 9. Use a conditional expression.
    age_group = "Adult" if is_adult else "Minor"


    # 10. Print the Boolean variable and age group.
    print("Adult:", is_adult)
    print("Age group:", age_group)