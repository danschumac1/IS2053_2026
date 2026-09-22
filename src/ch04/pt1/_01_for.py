# python ./src/ch04/pt1/_01_for.py
# THIS SCRIPT INTRODUCES THE for LOOP

# A for LOOP PROCESSES EACH ITEM IN A SEQUENCE.

import time

for day in ["Tuesday", "Thursday", "Saturday"]:
    time.sleep(.5)  # Pauses execution for half a second
    print("Study Python on", day)

print("Schedule complete.")

print()

# The loop variable stores one value at a time.

for number in [2, 4, 6, 8, 10]:
    time.sleep(.5)  # Pauses execution for half a second

    print("Current number:", number)