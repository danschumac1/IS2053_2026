# python ./src/ch04/pt1/_00_repetition.py
# THIS SCRIPT SHOWS WHY LOOPS ARE USEFUL

# Without a loop:
print("Complete one practice problem.")
print("Complete one practice problem.")
print("Complete one practice problem.")
print("Complete one practice problem.")
print("Complete one practice problem.")

print()

# Here is the main idea. With a loop:
for repetition in [1, 2, 3, 4, 5]:
    print("Complete one practice problem.")

# why does this matter? 
# imaging we had a type (or worse a bug) in our copy pasted print statements
