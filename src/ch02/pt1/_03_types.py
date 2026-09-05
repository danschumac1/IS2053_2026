# python ./src/ch02/pt1/_03_types.py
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