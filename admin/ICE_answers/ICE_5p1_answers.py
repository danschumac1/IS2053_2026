# ICE 5.1 ANSWER KEY
# Run with:
# python ./admin/ICE_answers/ICE_5p1_answers.py


# ============================================================
# IMPORTS
# ============================================================

import math
import random
import ice_5p1_utils


# ============================================================
# GLOBAL CONSTANTS
# ============================================================

MILES_TO_KILOMETERS = 1.60934
CUPCAKES_PER_BOX = 6


# ============================================================
# FUNCTION DEFINITIONS
# ============================================================

def convert_distance():
    miles = float(input("Enter a distance in miles: "))

    kilometers = miles * MILES_TO_KILOMETERS

    print(f"The original distance is {miles:.2f} miles.")
    print(
        f"The converted distance is "
        f"{kilometers:.2f} kilometers."
    )


def calculate_pay(
    hours_worked: float,
    hourly_rate: float
) -> float:
    gross_pay = hours_worked * hourly_rate

    return gross_pay


def is_comfortable_temperature(
    temperature: float
) -> bool:
    if temperature >= 68 and temperature <= 78:
        return True
    else:
        return False


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():
    # ========================================================
    # 1. GLOBAL CONSTANT
    # ========================================================

    convert_distance()


    # ========================================================
    # 2. RANDOM NUMBERS
    # ========================================================

    number1 = random.randint(2, 8)
    number2 = random.randint(2, 8)

    print(
        f"What is {number1} multiplied by {number2}?"
    )

    user_answer = int(input("Enter your answer: "))

    correct_answer = number1 * number2

    if user_answer == correct_answer:
        print("Your answer is correct!")
    else:
        print(
            f"Your answer is incorrect. The correct answer "
            f"was {correct_answer}."
        )


    # ========================================================
    # 3. VALUE-RETURNING FUNCTION
    # ========================================================

    hours_worked = float(
        input("Enter the number of hours worked: ")
    )

    hourly_rate = float(
        input("Enter the hourly pay rate: $")
    )

    gross_pay = calculate_pay(
        hours_worked,
        hourly_rate
    )

    print(
        f"The employee's gross pay is ${gross_pay:.2f}."
    )


    # ========================================================
    # 4. BOOLEAN FUNCTION
    # ========================================================

    temperature = float(
        input("Enter the current temperature: ")
    )

    if is_comfortable_temperature(temperature):
        print(
            "The temperature is in the comfortable range."
        )
    else:
        print(
            "The temperature is outside the comfortable range."
        )


    # ========================================================
    # 5. MATH MODULE
    # ========================================================

    number_of_cupcakes = int(
        input("Enter the number of cupcakes: ")
    )

    number_of_boxes = math.ceil(
        number_of_cupcakes / CUPCAKES_PER_BOX
    )

    print(
        f"Packaging {number_of_cupcakes} cupcakes requires "
        f"{number_of_boxes} boxes."
    )


    # ========================================================
    # 6. IMPORTING FROM A CUSTOM MODULE
    # ========================================================

    my_num = int(input("Enter a whole number: "))

    doubled_num = ice_5p1_utils.times_two(my_num)

    print(
        f"The original number was {my_num}, and twice that "
        f"number is {doubled_num}."
    )


# ============================================================
# START THE PROGRAM
# ============================================================

if __name__ == "__main__":
    main()