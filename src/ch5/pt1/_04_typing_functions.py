# python ./src/ch5/pt1/_04_typing_functions.py
# THIS SCRIPT INTRODUCES TYPE HINTS IN FUNCTIONS

# Type hints describe the type of data a function expects
# and the type of data it returns.
#
# General format:
#
# def function_name(parameter: type) -> return_type:
#
# Type hints do not automatically convert values.
# They help programmers understand how a function
# is intended to be used.


# ============================================================
# 1. VOID FUNCTION WITH A PARAMETER
# ============================================================

# The name parameter should receive a string.
# This function displays output but does not return a value.

def display_greeting(name: str):
    print(f"Hello, {name}.")
    print("It is nice to meet you.")


my_name = input("Enter your name: ")

display_greeting(my_name)
# we get a squiggle if we throw something wrong in


print()


# ============================================================
# 2. VALUE-RETURNING FUNCTION WITH A float
# ============================================================

# The number1 parameter should receive a float.
# The function returns a float.

def square_number(number1: float) -> float:
    squared_number = number1 ** 2

    return squared_number


my_number = float(input("Enter a number: "))

answer = square_number(my_number)


# now you can hover and see that answer is a float.
# you can do answer. and see auto complete

print(
    f"The square of {my_number:.2f} "
    f"is {answer:.2f}."
)


print()


# ============================================================
# 3. VALUE-RETURNING FUNCTION WITH A str
# ============================================================

# The my_name parameter should receive a string.
# The function returns a new string.

def create_formal_name(my_name: str) -> str:
    new_name = f"Professor {my_name}"

    return new_name


my_name = input("Enter your name: ")

new_name = create_formal_name(my_name)

print(f"Your new name is {new_name}.")


print()


# ============================================================
# 4. MULTIPLE PARAMETERS
# ============================================================

# Each parameter can have its own type hint.
# The arrow shows the type of value returned.

def calculate_total(number1: float, number2: float) -> float:
    total = number1 + number2

    return total


first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

total = calculate_total(first_number, second_number)

print(
    f"The total of {first_number:.2f} and "
    f"{second_number:.2f} is {total:.2f}."
)