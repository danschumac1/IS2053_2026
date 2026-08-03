# python ./src/ch5/pt1/_02_void_functions.py
# THIS SCRIPT INTRODUCES VOID FUNCTIONS

# A void function performs a task but does not return a value.


# ============================================================
# 1. VOID FUNCTION WITHOUT INPUT OR A RETURN VALUE
# ============================================================

# This function:
# 1. Does not ask the user for input.
# 2. Does not accept an argument.
# 3. Does not return a value.
# 4. Prints a message when it is called.

def display_welcome_message():
    print("Welcome to the program.")
    print("Today, we are learning about functions.")


# Defining a function does not execute it.
# We must call the function.

display_welcome_message()


print()


# A function can be called more than once.

display_welcome_message()


print()


# ============================================================
# 2. VOID FUNCTION WITH INPUT
# ============================================================

# This function asks the user for input.
#
# The input is stored in a local variable.
# A local variable can only be used inside the function
# where it was created.
#
# The function displays the result instead of returning it.

def display_personal_greeting():
    name = input("Enter your name: ")

    print(f"Hello, {name}.")
    print("It is nice to meet you.")


display_personal_greeting()


print()


# This function asks the user for two numbers.
# It calculates and displays their total.
#
# The function does not return the total.

def display_total():
    number1 = float(input("Enter the first number: "))
    number2 = float(input("Enter the second number: "))

    total = number1 + number2

    print(
        f"The total of {number1:.2f} and "
        f"{number2:.2f} is {total:.2f}."
    )


display_total()