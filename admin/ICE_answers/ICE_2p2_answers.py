# ICE 2.2
# Run with:
# python ./src/ch2/pt2/ICE_2p2.py

# GAME NIGHT COST CALCULATOR


# 1. Ask for the host's first and last name.
first_name = input("Enter the host's first name: ")
last_name = input("Enter the host's last name: ")

# Join the names using string concatenation.
host_name = first_name + " " + last_name


# 2. Ask for the following values:
# - cost of food
# - cost of drinks
# - number of guests

food_cost = float(input("Enter the cost of food: "))
drink_cost = float(input("Enter the cost of drinks: "))
number_of_guests = int(input("Enter the number of guests: "))

# Convert the values to the appropriate numeric types.
food_cost = float(food_cost)
drink_cost = float(drink_cost)
number_of_guests = int(number_of_guests)


# 3. Calculate the subtotal.
subtotal = food_cost + drink_cost


# 4. A service fee of 10% is added to the subtotal.
service_fee = subtotal * 0.10


# 5. Calculate the final total.
total_cost = subtotal + service_fee


# 6. Calculate the cost per guest.
# Be sure the addition happens before the division.
cost_per_guest = total_cost / number_of_guests



# 7. Use f-strings and formatting to display this receipt.
# All money values should:
# - include a dollar sign
# - include commas when needed
# - show exactly two decimal places

print()
print("GAME NIGHT RECEIPT")
print("------------------")
print(f"Host: {host_name}")
print(f"Guests: {number_of_guests}")
print(f"Food:          ${food_cost:,.2f}")
print(f"Drinks:        ${drink_cost:,.2f}")
print(f"Service fee:   ${service_fee:,.2f}")
print(f"Total:         ${total_cost:,.2f}")
print(f"Cost per guest:${cost_per_guest:,.2f}")


# 8. Print one final message using an f-string:
# Thanks, first_name last_name! Each guest owes $cost_per_guest.
print(f"Thanks, {host_name}! Each guest owes ${cost_per_guest}.")
# 9 optional challenge: format the cost per guest to show exactly two decimal places.

print(f"Thanks, {host_name}! Each guest owes ${cost_per_guest:,.2f}.")