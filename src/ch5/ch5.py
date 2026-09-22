#######################################################################
# CHAPTER 5: FUNCTIONS
#######################################################################


#######################################################################
# DEFINING A FUNCTION
#######################################################################

# A function is a named group of statements that performs a task.
#
# We use the def keyword to DEFINE a function.
#
# IMPORTANT:
# Defining a function does NOT run it.

def say_hello():
    print("Hello!")
    print("Welcome to class!")


#######################################################################
# CALLING A FUNCTION
#######################################################################

# To actually RUN a function, we CALL it.
#
# Notice:
# - no def
# - no colon
# - just the function name followed by ()

say_hello()


#######################################################################
# CALLING A FUNCTION MORE THAN ONCE
#######################################################################

# One benefit of functions is CODE REUSE.
# We define the instructions once and can use them many times.

say_hello()
say_hello()
say_hello()


#######################################################################
# VOID FUNCTIONS
#######################################################################

# A void function performs an action but does not return a value.

def display_warning():
    print("WARNING!")
    print("Your battery is low.")


display_warning()


#######################################################################
# FUNCTIONS HELP US BREAK LARGE TASKS INTO SMALLER TASKS
#######################################################################

# Imagine all of the steps needed to make a PB&J sandwich.
#
# Instead of putting everything in one giant block of code,
# we can divide the task into smaller functions.

def get_ingredients():
    print("Get the bread.")
    print("Get the peanut butter.")
    print("Get the jelly.")


def make_sandwich():
    print("Place two slices of bread on a plate.")
    print("Spread peanut butter on one slice.")
    print("Spread jelly on the other slice.")
    print("Put the slices together.")


def eat_sandwich():
    print("Eat and enjoy the sandwich!")


def clean_up():
    print("Put the ingredients away.")
    print("Wash the knife.")
    print("Clean the plate.")


# Now the overall task is much easier to understand.

get_ingredients()
make_sandwich()
eat_sandwich()
clean_up()


#######################################################################
# A MAIN FUNCTION
#######################################################################

# It is common to put the main logic of our program inside
# a function called main().

def main():
    get_ingredients()
    make_sandwich()
    eat_sandwich()
    clean_up()


# Calling main starts the program.

main()


#######################################################################
# PARAMETERS
#######################################################################

# Sometimes a function needs information in order to do its job.
#
# A PARAMETER is a variable listed inside the function definition.

def greet_student(name):
    print(f"Hello, {name}!")


# Here, name is the parameter.


#######################################################################
# ARGUMENTS
#######################################################################

# An ARGUMENT is the actual value that we give the function
# when we call it.

greet_student("Carlos")
greet_student("Jasmine")
greet_student("Tiffany")


# "Carlos", "Jasmine", and "Tiffany" are arguments.


#######################################################################
# MULTIPLE PARAMETERS
#######################################################################

# Functions can have more than one parameter.

def display_score(student, score):
    print(f"{student}'s score is {score}.")


display_score("Carlos", 95)
display_score("Jasmine", 88)


#######################################################################
# POSITIONAL ARGUMENTS
#######################################################################

# Normally, arguments are matched to parameters by POSITION.

def introduce(name, major):
    print(f"My name is {name}.")
    print(f"My major is {major}.")


introduce("Dan", "Computer Science")


#######################################################################
# KEYWORD ARGUMENTS
#######################################################################

# We can also name the arguments when calling the function.

introduce(name="Dan", major="Computer Science")


#######################################################################
# VALUE-RETURNING FUNCTIONS
#######################################################################

# Some functions calculate a value and GIVE IT BACK.
#
# We use the return keyword to return a value.

def square(number):
    result = number ** 2
    return result


answer = square(5)

print(answer)


#######################################################################
# RETURN EXAMPLE: TRIANGLE AREA
#######################################################################

# Parameters give the function the information it needs.
# return gives the result back to whoever called the function.

def calculate_triangle_area(base, height):
    area = base * height / 2
    return area


front_area = calculate_triangle_area(3, 3)
side_area = calculate_triangle_area(5, 1)
back_area = calculate_triangle_area(2, 4)

print(front_area)
print(side_area)
print(back_area)


#######################################################################
# USING RETURNED VALUES IN CALCULATIONS
#######################################################################

total_area = front_area + side_area + back_area

print(f"Total area: {total_area} square yards")


#######################################################################
# YOU DO NOT ALWAYS HAVE TO SAVE THE RETURN VALUE
#######################################################################

# We can use a returned value directly.

print(calculate_triangle_area(10, 6))


#######################################################################
# RETURN VS PRINT
#######################################################################

# These are NOT the same thing.


def print_double(number):
    print(number * 2)


def return_double(number):
    return number * 2


# This displays the answer...

print_double(5)


# ...but this gives the answer back so we can store it.

answer = return_double(5)

print(answer)


#######################################################################
# WHY RETURN IS USEFUL
#######################################################################

# Because the value comes back, we can continue using it.

answer = return_double(5)

new_answer = answer + 10

print(new_answer)


#######################################################################
# LOCAL VARIABLES
#######################################################################

# Variables created inside a function are LOCAL variables.
#
# They only exist inside that function.

def calculate_total():
    price = 10
    tax = 2
    total = price + tax

    print(total)


calculate_total()


# This would cause an error:
#
# print(total)
#
# total only exists inside calculate_total().


#######################################################################
# LOCAL VARIABLES CAN HAVE THE SAME NAME
#######################################################################

# Different functions can have local variables with the same name.

def function_one():
    number = 10
    print(number)


def function_two():
    number = 100
    print(number)


function_one()
function_two()


#######################################################################
# PARAMETERS ARE LOCAL VARIABLES TOO
#######################################################################

def show_number(number):
    print(number)


show_number(42)


# number only exists inside show_number().
#
# This would cause an error:
#
# print(number)


#######################################################################
# GLOBAL VARIABLES
#######################################################################

# A global variable is created OUTSIDE all functions.
#
# Functions in the same file can access it.

school = "UTSA"


def display_school():
    print(school)


display_school()


#######################################################################
# GLOBAL CONSTANTS
#######################################################################

# Constants are values that we do not intend to change.
#
# By convention, constants use ALL_CAPS.

TAX_RATE = 0.0825


def calculate_tax(price):
    tax = price * TAX_RATE
    return tax


tax = calculate_tax(100)

print(f"Tax: ${tax:.2f}")


#######################################################################
# ANOTHER GLOBAL CONSTANT EXAMPLE
#######################################################################

SQUARE_FEET_PER_ACRE = 43560


def convert_to_acres(square_feet):
    acres = square_feet / SQUARE_FEET_PER_ACRE
    return acres


land_size = convert_to_acres(87120)

print(f"Acres: {land_size}")


#######################################################################
# IMPORTING MODULES
#######################################################################

# Modules contain functions that other programmers have already written.
#
# Python comes with many built-in modules.

import math


number = 25

answer = math.sqrt(number)

print(answer)


#######################################################################
# MORE MATH MODULE EXAMPLES
#######################################################################

print(math.sqrt(81))
print(math.ceil(4.2))
print(math.floor(4.9))
print(math.pi)


#######################################################################
# FUNCTIONS CAN CALL OTHER FUNCTIONS
#######################################################################

def get_name():
    name = input("What is your name? ")
    return name


def greet(name):
    print(f"Hello, {name}!")


def main():
    student_name = get_name()
    greet(student_name)


main()


#######################################################################
# THE if __name__ == "__main__": IDIOM
#######################################################################

# A common Python program structure looks like this:
#
# 1. imports
# 2. constants
# 3. functions
# 4. main()
# 5. start the program


def display_message():
    print("The program is running!")


def main():
    display_message()


if __name__ == "__main__":
    main()


#######################################################################
# PUTTING IT ALL TOGETHER
#######################################################################

# This program calculates the total area of three triangular lawns
# and converts the result from square feet to acres.

SQUARE_FEET_PER_ACRE = 43560


def calculate_triangle_area(base, height):
    area = base * height / 2
    return area


def convert_to_acres(square_feet):
    acres = square_feet / SQUARE_FEET_PER_ACRE
    return acres


def main():
    front_area = calculate_triangle_area(300, 200)
    side_area = calculate_triangle_area(250, 150)
    back_area = calculate_triangle_area(400, 225)

    total_square_feet = front_area + side_area + back_area

    total_acres = convert_to_acres(total_square_feet)

    print(f"Total square feet: {total_square_feet}")
    print(f"Total acres: {total_acres:.2f}")


if __name__ == "__main__":
    main()