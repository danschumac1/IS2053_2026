# python ./src/ch5/pt1/_01_imports.py
# THIS SCRIPT INTRODUCES import STATEMENTS

# Python's standard library contains modules.
# A module is a file containing Python code.
#
# The import statement allows us to use the contents
# of another module.
#
# Don't forget in vs code you can `ctrl + space` to see options 
#   and hover to see details


import random
from math import sqrt

def main():
    number = random.randint(1, 10)

    print("Random number:", number)


    print()


    # A random number can represent an outcome.

    COIN_HEADS = 1
    COIN_TAILS = 2

    coin = random.randint(COIN_HEADS, COIN_TAILS)

    if coin == COIN_HEADS:
        print("Heads")
    else:
        print("Tails")


    print()






    # When using:
    #
    # import random
    #
    # we write the module name before the function name.

    die_roll = random.randint(1, 6)

    print("You rolled:", die_roll)


    print()


    # It is possible to import a specific function.


    number = 81

    print(f"The square root of {number} is {sqrt(number)}.")

if __name__ == "__main__":
    main()