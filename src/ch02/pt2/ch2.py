# python ./ch2.py
print("Hello, world!")

########################################################################
# COMMENTS DON'T DO ANYTHING AND THAT IS WHY WE LOVE THEM
# I often use comments that write the command I need to 
# copy into my terminal to run the script.
# can use ctrl + /

########################################################################
# A VARIABLE STORES A VALUE SO WE CAN USE IT LATER
course_name = "Introduction to Programming"
instructor_name = "Mr. Schumacher"
number_of_students = 39 # I think

print(course_name)
print(instructor_name)
print(number_of_students)
print() # empty prints will create a blank line in the output
print() 

# We can use variables inside a larger print statement.
print("Course:", course_name)
print("Instructor:", instructor_name)
print("Students:", number_of_students)
print() # empty prints will create a blank line in the output
print() 

# Variables can change.
number_of_students = 26

print("Updated number of students:", number_of_students)


########################################################################
# THIS SCRIPT INTRODUCES BASIC DATA TYPES

course_name = "Introduction to Programming"
number_of_students = 40
average_grade = 87.5
class_is_fun = True

# Python's type() function tells us the type of a value.
print(course_name)
print(type(course_name))

print(number_of_students)
print(type(number_of_students))

print(average_grade)
print(type(average_grade))

print(class_is_fun)
print(type(class_is_fun))

# Strings and numbers behave differently.
print("10" + "5")  # String concatenation
print(10 + 5)      # Numeric addition

# This causes an error because Python cannot add a string and an integer.
# Uncomment it during the code-along.
# print("There are " + number_of_students + " students.")

# One solution is to separate values with commas.
print("There are", number_of_students, "students.")

# Another solution is to convert the number to a string.
print("There are " + str(number_of_students) + " students.")


########################################################################
# THIS SCRIPT INTRODUCES USER INPUT
# THE input() FUNCTION ALWAYS RETURNS A STRING

name = input("What is your name? ")
print("Hello,", name)
input() # empty input() will pause the program until the user presses enter

favorite_food = input("What is your favorite food? ")
print(name, "likes", favorite_food)

# Even when the user types a number, input() returns a string.
age_str = input("How old are you? ")
input() # pause the program

# AS AN EXAMPLE
# CRASH THE CODE BY ADDING A NUMBER TO A STRING

print("You entered:", age_str)
print("The type of age is:", type(age_str))

# This would concatenate strings instead of performing addition.
print("Next year, without conversion:", age_str + "1")

# Convert the input into an integer before doing arithmetic.
age_int = int(age_str)

print("The converted type is:", type(age_int))
print("Next year, you will be", age_int + 1)

########################################################################
# THIS SCRIPT GOES OVER BASIC CALCULATIONS

num_1 = 10
num_2 = 6

# Addition
my_sum = num_1 + num_2
print("The sum is:", my_sum)

# Subtraction
my_difference = num_1 - num_2
print("The difference is:", my_difference)

# Multiplication
my_product = num_1 * num_2
print("The product is:", my_product)

# Division
my_quotient = num_1 / num_2
print("The quotient is:", my_quotient)

# integer division
my_int_quotient = num_1 // num_2
print("The integer quotient is:", my_int_quotient)

# Modulus (remainder)
my_remainder = num_1 % num_2
print("The remainder is:", my_remainder)

# exponentiation
my_power = num_1 ** num_2
print("The power is:", my_power)



########################################################################

# THIS SCRIPT INTRODUCES OPERATOR PRECEDENCE

result_1 = 4 + 3 * 2
result_2 = (4 + 3) * 2

print("Without parentheses:", result_1)
print("With parentheses:", result_2)


# Python performs exponentiation before multiplication.
result_3 = 2 * 3 ** 2
result_4 = (2 * 3) ** 2

print("Exponent first:", result_3)
print("Parentheses first:", result_4)


# Predict the result before running this line.
final_result = 20 - 6 / 2 + 3

print("Final result:", final_result)



########################################################################
# THIS SCRIPT CONVERTS FORMULAS INTO PYTHON CODE

# Formula:
# distance = speed * time

# when teaching this, first don't include "float() wrapper"
speed = float(input("Enter your speed in miles per hour: "))
time = float(input("Enter the number of hours traveled: "))

distance = speed * time

print("Distance traveled:", distance, "miles")


# Formula:
# area = length * width

length = float(input("Enter the room length: "))
width = float(input("Enter the room width: "))

area = length * width

print("Room area:", area, "square feet")


# Formula:
# average = (value_1 + value_2 + value_3) / 3

rating_1 = float(input("Enter the first rating: "))
rating_2 = float(input("Enter the second rating: "))
rating_3 = float(input("Enter the third rating: "))

average_rating = (rating_1 + rating_2 + rating_3) / 3

print("Average rating:", average_rating)



########################################################################
#  THIS SCRIPT INTRODUCES STRING CONCATENATION
# CONCATENATION JOINS STRINGS TOGETHER

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

# when teaching this, first don't include " " space. 
full_name = first_name + " " + last_name

print(full_name)


favorite_game = input("Enter your favorite game: ")

message = full_name + "'s favorite game is " + favorite_game + "."

print(message)


# This joins strings. It does not perform addition.
print("10" + "5")

# This performs numeric addition.
print(10 + 5)


########################################################################
#  THIS SCRIPT INTRODUCES F-STRINGS

name = input("Enter your name: ")
favorite_food = input("Enter your favorite food: ")
number_of_orders = int(input("How many times did you order it this month? "))

print(f"{name}'s favorite food is {favorite_food}.")
print(f"{name} ordered it {number_of_orders} times this month.")


# Expressions can appear inside the braces.
price = 8
quantity = 3

print(f"{quantity} items at ${price} each cost ${price * quantity}.")
print(f"If you buy one more, you will have {quantity + 1} items.")


########################################################################
# This isn't necessary. But makes things look nice. 
# Reference later if you need it. 
# THIS SCRIPT INTRODUCES FORMATTED OUTPUT

item_name = "Wireless Mouse"
price = 24.5
quantity = 3
subtotal = price * quantity

# Display two digits after the decimal point.
print(f"Price: ${price:.2f}")
print(f"Subtotal: ${subtotal:.2f}")

# Display commas in large numbers.
download_count = 1250000

print(f"Downloads: {download_count:,}")

# Display a decimal as a percentage.
completion_rate = 0.875

print(f"Course completed: {completion_rate:.1%}")

# Align output using field widths.
print()
print(f"{'Item':<20}{'Quantity':>10}{'Price':>12}")
print(f"{item_name:<20}{quantity:>10}{price:>12.2f}")