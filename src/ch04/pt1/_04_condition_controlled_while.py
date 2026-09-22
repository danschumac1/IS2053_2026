# python ./src/ch04/pt1/_03_while.py
# THIS SCRIPT INTRODUCES THE while LOOP

# A while LOOP REPEATS AS LONG AS ITS CONDITION IS True.

# python ./src/ch4/pt1/_04_condition_controlled_while.py
# THIS SCRIPT USES INPUT TO CONTROL A while LOOP

keep_going = "yes"

while keep_going == "yes":
    number = int(input("Enter a whole number: "))

    print(f"{number} squared is {number ** 2}.")

    keep_going = input("Calculate another? (yes/no): ")

print("Goodbye!")


# CONTINUE UNTIL THE USER ENTERS THE CORRECT WORD

secret_word = input("Enter the secret word: ")

while secret_word != "python":
    print("That is not correct.")
    secret_word = input("Try again: ")

print("Correct!")


# COUNTER CONTROLS.

number_of_rounds = int(input("How many rounds will you complete? "))

current_round = 1

while current_round <= number_of_rounds:
    print(f"Beginning round {current_round}.")
    current_round += 1

print("All rounds complete!")


# COUNTER CONTROLS BACKWARD.
seconds = 5
while seconds > 0:
    print(seconds)
    seconds -= 1

print("Launch!")



# # python ./src/ch4/pt1/_06_infinite_loops.py
# THIS SCRIPT DEMONSTRATES INFINITE LOOPS

# This loop works because count changes.

count = 1

while count <= 5:
    print(count)
    count += 1


# BE AWARE OF INFINATE LOOPS!
# This loop never updates count.
# Uncomment it during class.
# Stop it with Ctrl+C.

# count = 1
#
# while count <= 5:
#     print(count)


# This loop updates count in the wrong direction.

# count = 1
#
# while count <= 5:
#     print(count)
#     count -= 1