# python ./src/ch03/pt2/_01_nested_decisions.py
# THIS SCRIPT INTRODUCES NESTED DECISIONS
# A NESTED DECISION IS AN if STATEMENT INSIDE ANOTHER if STATEMENT

age = int(input("Enter your age: "))

if age >= 18:
    has_id = input("Do you have an ID? Enter yes or no: ")

    if has_id == "yes":
        print("You may enter the event.")
    else:
        print("You need an ID to enter.")
else:
    print("You must be at least 18 to enter.")