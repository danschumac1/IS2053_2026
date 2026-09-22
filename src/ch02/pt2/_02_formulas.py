# python ./src/ch02/pt2/_02_formulas.py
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