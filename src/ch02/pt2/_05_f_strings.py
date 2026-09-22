# python ./src/ch02/pt2/_05_f_strings.py
# THIS SCRIPT INTRODUCES F-STRINGS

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