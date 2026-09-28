# CHAPTERS 2-5 BLITZ REVIEW
#######################################################################
# CHAPTER 2: VARIABLES, TYPES, INPUT, MATH, STRINGS
#######################################################################
# VARIABLES + ASSIGNMENT
# A variable stores a value so we can use it later.

course_name = "Introduction to Programming"
number_of_students = 39
print(course_name)
print(number_of_students)


# Variables can change.
number_of_students = 26
print(number_of_students)



# BASIC DATA TYPES
name = "Dan"          # string / str
age = 30              # integer / int
height = 5.9          # floating-point / float
likes_python = True   # boolean / bool

print(name)
print(type(name))

print(age)
print(type(age))

print(height)
print(type(height))

print(likes_python)
print(type(likes_python))


# STRINGS VS NUMBERS
print("10" + "5")
print(10 + 5)

# "10" + "5" -> "105"
# 10 + 5     -> 15


# INPUT
# input() ALWAYS returns a string.
name = input("What is your name? ")

print(name)
print(type(name))


age = input("How old are you? ")

print(age)
print(type(age))



# TYPE CONVERSION
age = int(input("How old are you? "))

print(type(age))
print(f"Next year you will be {age + 1}.")


price = float(input("Enter a price: "))

print(type(price))
print(price)



# BASIC MATH
num_1 = 10
num_2 = 3

print(num_1 + num_2)    # addition
print(num_1 - num_2)    # subtraction
print(num_1 * num_2)    # multiplication
print(num_1 / num_2)    # division
print(num_1 // num_2)   # integer division
print(num_1 % num_2)    # remainder / modulus
print(num_1 ** num_2)   # exponentiation



# STRING CONCATENATION
first_name = input("Enter first name: ")
last_name = input("Enter last name: ")

full_name = first_name + " " + last_name

print(full_name)



# F-STRINGS
favorite_food = input("Favorite food: ")

print(f"{full_name}'s favorite food is {favorite_food}.")


price = 8
quantity = 3

print(f"{quantity} items at ${price} each cost ${price * quantity}.")


#######################################################################
# CHAPTER 3: BOOLEANS + DECISION STRUCTURES
#######################################################################
# BOOLEAN EXPRESSIONS
age = 20

print(age > 18)
print(age >= 18)
print(age < 18)
print(age <= 18)
print(age == 18)
print(age != 18)

# IMPORTANT: = VS ==
# =  means assignment
# == means comparison

score = 90

print(score == 90)


# IF STATEMENT
temperature = float(input("Enter temperature: "))

if temperature > 95:
    print("It's hot!")



# IF / ELSE
score = int(input("Enter your score: "))

if score >= 70:
    print("PASS")
else:
    print("FAIL")



# IF / ELIF / ELSE
temperature = float(input("Enter temperature: "))

if temperature > 95:
    print("It's hot!")

elif temperature < 40:
    print("It's cold!")

else:
    print("It's nice outside!")



# AND
age = 20
has_ticket = True

if age >= 18 and has_ticket:
    print("You may enter.")


# OR
day = input("Enter the day: ")

if day == "Saturday" or day == "Sunday":
    print("It is the weekend.")
else:
    print("It is a weekday.")


# NOT
door_locked = False

if not door_locked:
    print("The door is unlocked.")


#######################################################################
# CHAPTER 4: REPETITION STRUCTURES
#######################################################################
# FOR LOOPS
for number in [1, 2, 3, 4, 5]:
    print(number)




# RANGE()
# range(stop)
for number in range(5):
    print(number)

# range(start, stop)
for number in range(1, 6):
    print(number)

# range(start, stop, step)
for number in range(0, 10, 2):
    print(number)


# COUNTING BACKWARDS
for number in range(5, 0, -1):
    print(number)

print("BLASTOFF!")



# WHILE LOOPS
number = 1

while number <= 5:
    print(number)

    number += 1



# WATCH OUT FOR INFINITE LOOPS
# What is wrong with this?

# number = 1

# while number <= 5:
#     print(number)

# AUGMENTED ASSIGNMENT
number = 10

number += 5
print(number)

number -= 2
print(number)

number *= 3
print(number)

number /= 2
print(number)


# ACCUMULATORS
total = 0

for number in range(1, 6):

    total += number

print(f"Total: {total}")




# BREAK
for number in range(10):

    if number == 5:
        break

    print(number)


# CONTINUE
for number in range(10):

    if number == 5:
        continue

    print(number)





#######################################################################
# CHAPTER 5: FUNCTIONS
#######################################################################

# DEFINING + CALLING A FUNCTION
# Defining a function does NOT run it.

def say_hello():
    print("Hello!")
    print("Welcome to class!")


say_hello()
say_hello()


# PARAMETERS + ARGUMENTS
# A parameter is a variable in the function definition.
# An argument is the value passed into the function.

def greet_student(name):
    print(f"Hello, {name}!")


greet_student("Carlos")
greet_student("Jasmine")


# Functions can have multiple parameters.

def display_score(student, score):
    print(f"{student}'s score is {score}.")


display_score("Carlos", 95)


# RETURN VALUES
# return sends a value back to where the function was called.

def square(number):
    return number ** 2


answer = square(5)

print(answer)


# PRINT VS RETURN
# print() displays a value.
# return gives a value back so we can keep using it.

def double(number):
    return number * 2


answer = double(5)

print(answer)
print(answer + 10)


# LOCAL VARIABLES
# Variables created inside a function only exist inside that function.

def calculate_total():
    price = 10
    tax = 2
    total = price + tax

    print(total)


calculate_total()

# This would cause an error:
# print(total)


#######################################################################
# PUTTING IT TOGETHER
#######################################################################

def calculate_average(total, count):
    return total / count


def get_letter_grade(average):

    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


total = 0

for score_number in range(3):
    score = float(input("Enter a score: "))
    total += score


average = calculate_average(total, 3)
letter_grade = get_letter_grade(average)

print(f"Average: {average:.2f}")
print(f"Letter grade: {letter_grade}")
