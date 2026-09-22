# python ./src/ch02/pt1/_02_variables.py
# THIS SCRIPT INTRODUCES VARIABLES
# A VARIABLE STORES A VALUE SO WE CAN USE IT LATER

course_name = "Introduction to Programming"
instructor_name = "Mr. Schumacher"
number_of_students = 25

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