# python ./src/ch04/pt2/_03_input_validation.py
# THIS SCRIPT INTRODUCES INPUT VALIDATION LOOPS

# An input validation loop checks whether input is acceptable.
# If the input is invalid, the program asks for it again.

age = int(input("Enter an age from 0 through 120: "))

while age < 0 or age > 120:
    print("Invalid age.")
    age = int(input("Enter an age from 0 through 120: "))

print(f"Accepted age: {age}")


print()


# This pattern is sometimes called:
# 1. Priming read: get input before the loop.
# 2. Validation test: check the input in the while condition.
# 3. Error message.
# 4. Read the input again.

hours = float(input("Enter hours worked: "))

while hours < 0:
    print("Hours cannot be negative.")
    hours = float(input("Enter hours worked: "))

hourly_rate = float(input("Enter the hourly rate: $"))

while hourly_rate < 0:
    print("Hourly rate cannot be negative.")
    hourly_rate = float(input("Enter the hourly rate: $"))

gross_pay = hours * hourly_rate

print(f"Gross pay: ${gross_pay:.2f}")