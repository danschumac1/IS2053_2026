# python ./src/ch5/pt1/_03_value_returning_functions.py
# THIS SCRIPT INTRODUCES VALUE-RETURNING FUNCTIONS

# A value-returning function sends a value back
# to the part of the program that called it.
#
# The return statement sends the value back.


# ============================================================
# 1. RETURNING A VALUE
# ============================================================

def get_number():
    number = float(input("Enter a number: "))

    return number


# The returned value is assigned to my_number.

my_number = get_number()

print(f"You entered {my_number:.2f}.")


print()


# ============================================================
# 2. ACCEPTING ARGUMENTS AND RETURNING A VALUE
# ============================================================

# This function accepts two numbers as arguments.
# It calculates their total and returns it.

def calculate_total(number1, number2):
    total = number1 + number2

    return total


first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

answer = calculate_total(first_number, second_number)

print(
    f"The total of {first_number:.2f} and "
    f"{second_number:.2f} is {answer:.2f}."
)


print()


# ============================================================
# 3. USING A RETURNED VALUE IN ANOTHER CALCULATION
# ============================================================

TAX_RATE = 0.0825


def calculate_tax(price):
    tax = price * TAX_RATE

    return tax


item_price = float(input("Enter the item's price: $"))

item_tax = calculate_tax(item_price)
total_price = item_price + item_tax

print(f"The tax is ${item_tax:.2f}.")
print(f"The total price is ${total_price:.2f}.")