# python ./src/ch02/pt2/_03_concatenation.py
# THIS SCRIPT INTRODUCES STRING CONCATENATION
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