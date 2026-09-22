# python ./src/ch02/pt1/_04_input.py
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