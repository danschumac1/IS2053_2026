# python ./src/ch03/pt2/_07_named_constants.py
# THIS SCRIPT INTRODUCES NAMED CONSTANTS

# how is this different than non-capital letters?
# convention, & scope.
SALES_TAX_RATE = 0.0825
DELIVERY_FEE = 4.99

item_price = float(input("Enter the item price: "))
quantity = int(input("Enter the quantity: "))

subtotal = item_price * quantity
sales_tax = subtotal * SALES_TAX_RATE
total = subtotal + sales_tax + DELIVERY_FEE

print(f"Subtotal:  ${subtotal:.2f}")
print(f"Sales tax: ${sales_tax:.2f}")
print(f"Delivery:  ${DELIVERY_FEE:.2f}")
print(f"Total:     ${total:.2f}")