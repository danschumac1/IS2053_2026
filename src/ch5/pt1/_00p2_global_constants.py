# python ./src/ch5/pt1/_00p2_global_constants.py

# Global constants are useful for values that are used
# in several parts of a program.

MINIMUM_SCORE = 0
MAXIMUM_SCORE = 100
PASSING_SCORE = 70


def main():
    score = float(input("Enter a test score: "))

    if score < MINIMUM_SCORE or score > MAXIMUM_SCORE:
        print("That score is outside the valid range.")
    elif score >= PASSING_SCORE:
        print("Passing score.")
    else:
        print("Not a passing score.")


if __name__ == "__main__":
    main()