# python ./src/ch04/pt2/_01_augmented_assignment.py
# THIS SCRIPT INTRODUCES AUGMENTED ASSIGNMENT OPERATORS

# Augmented assignment is a shorter way to update a variable.

score = 10

score = score + 5
print("After score = score + 5:", score)

score += 5
print("After score += 5:", score)


print()


# Common augmented assignment operators:

number = 20

number += 4
print("After += 4:", number)

number -= 3
print("After -= 3:", number)

number *= 2
print("After *= 2:", number)

number /= 7
print("After /= 7:", number)


print()


# Augmented assignment is especially useful with running totals.

total = 0

for value in [8, 3, 6, 5]:
    total += value
    print(f"Added {value}. Running total: {total}")

print(f"Final total: {total}")