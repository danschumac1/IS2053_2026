# python ./src/ch04/pt1/_02_range.py
# THIS SCRIPT INTRODUCES range()

import time  # this is completely unessicary. just makes it more visual.

# range(stop)
# Starts at 0 and stops before 5.
for number in range(5):
    print(number)
    time.sleep(.5)  # Pauses execution for half a second


print()


# range(start, stop)
# Starts at 1 and stops before 6.

for number in range(1, 6):
    print(number)
    time.sleep(.5)  # Pauses execution for half a second


print()


# range(start, stop, step)
# Starts at 2, stops before 11, and increases by 2.

for number in range(2, 11, 2):
    print(number)
    time.sleep(.5)  # Pauses execution for half a second


print()


# A negative step creates a countdown.

for number in range(5, 0, -1):
    print(number)
    time.sleep(.5)  # Pauses execution for half a second


print("Go!")