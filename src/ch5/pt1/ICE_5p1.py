# ICE 5.1
# Run with:
# python ./src/ch5/pt1/ICE_5p1.py


# ============================================================
# INSTRUCTIONS
# ============================================================

# 1. All print statements should be complete sentences.
#    Use f-strings, concatenation, or another formatting method.
#
# 2. Format all calculated decimal values to two decimal places.
#
# EXAMPLE:
# print(f"My number is {my_num:.2f}.")


# ============================================================
# 1. GLOBAL CONSTANT
# ============================================================

# Create a global constant named MILES_TO_KILOMETERS.
# Set it equal to 1.60934.
#
# Complete the convert_distance function.
#
# The function should:
# 1. Ask the user to enter a distance in miles.
# 2. Convert the distance to kilometers using the global constant.
# 3. Display the original distance.
# 4. Display the converted distance.
#
# Formula:
# kilometers = miles * MILES_TO_KILOMETERS
#
# After defining the function, call it.

MILES_TO_KILOMETERS = ...


def convert_distance():
    miles = ...

    kilometers = ...

    print(...)
    print(...)


convert_distance()


# ============================================================
# 2. RANDOM NUMBERS
# ============================================================

# Import the random module.
#
# Generate two random whole numbers from 2 through 8.
#
# Ask the user to multiply the two numbers.
#
# Display:
# "Correct!"
#
# or:
# "Incorrect. The correct answer was ANSWER."

import ...


number1 = ...
number2 = ...

print(...)

user_answer = ...

correct_answer = ...

if user_answer == correct_answer:
    print(...)
else:
    print(...)


# ============================================================
# 3. VALUE-RETURNING FUNCTION
# ============================================================

# Complete the calculate_pay function.
#
# The function should:
# 1. Accept the number of hours worked.
# 2. Accept the employee's hourly pay rate.
# 3. Calculate the employee's gross pay.
# 4. Return the gross pay.
#
# Ask the user to enter the hours worked and hourly pay rate.
# Call the function and display the returned gross pay.
#
# Formula:
# gross_pay = hours_worked * hourly_rate

def calculate_pay(
    hours_worked: float,
    hourly_rate: float
) -> float:
    gross_pay = ...

    return ...


hours_worked = ...
hourly_rate = ...

gross_pay = ...

print(...)


# ============================================================
# 4. BOOLEAN FUNCTION
# ============================================================

# Complete the is_comfortable_temperature function.
#
# The function should:
# 1. Accept a temperature as an argument.
# 2. Return True when the temperature is from 68 through 78.
# 3. Return False otherwise.
#
# Ask the user to enter the current temperature.
#
# Call the function in an if statement.
#
# Display:
# "The temperature is in the comfortable range."
#
# or:
# "The temperature is outside the comfortable range."

def is_comfortable_temperature(temperature: float) -> bool:
    if ...:
        return ...
    else:
        return ...


temperature = ...

if ...:
    print(...)
else:
    print(...)


# ============================================================
# 5. MATH MODULE
# ============================================================

# Import the math module.
#
# A bakery places six cupcakes in each box.
#
# Ask the user how many cupcakes need to be packaged.
#
# Use math.ceil() to determine how many boxes are needed.
#
# Examples:
# 12 cupcakes require 2 boxes.
# 13 cupcakes require 3 boxes.
#
# Display the number of cupcakes and boxes in a complete sentence.

import ...


CUPCAKES_PER_BOX = 6

number_of_cupcakes = ...

number_of_boxes = ...

print(...)

# ============================================================
# 6. IMPORTING FROM A CUSTOM MODULE
# ============================================================

# Create a file named utils.py (or similar) in the same folder as this file.
#
# Copy the following function into utils.py:
#
# def times_two(my_num: int) -> int:
#     return my_num * 2
#
# import your utils file
#
# Ask the user to enter a whole number.
# Pass the number to the times_two function.
# Store the returned value in a variable.
# Display the original number and the returned value
# in a complete sentence.

import ...

my_num = ...

doubled_num = ...

print(...)

# ============================================================
# FINAL STEP: ORGANIZE YOUR PROGRAM
# ============================================================

# After completing the ICE:
#
# 1. Create a copy of this file as a backup in case you make
#    a mistake while reorganizing the program.
#
# 2. Move all import statements to the top of the file.
#
# 3. Move all global constants below the import statements.
#
# 4. Move all function definitions below the global constants.
#
# 5. Create a main() function.
#
# 6. Move all remaining executable code into main().
#    This includes:
#    - Input statements
#    - Function calls
#    - Calculations outside functions
#    - Print statements outside functions
#
# 7. At the bottom of the file, add:

# if __name__ == "__main__":
#     main()