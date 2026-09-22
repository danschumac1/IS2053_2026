# python ./src/ch02/pt2/_06_formatting.py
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