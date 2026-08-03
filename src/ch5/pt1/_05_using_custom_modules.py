# python ./src/ch5/pt1/_05_using_custom_modules.py
# THIS SCRIPT IMPORTS A CUSTOM MODULE

# utils.py must be located in the same folder
# as this Python file.

import utils


def main():
    print("Temperature Converter")
    print("1. Fahrenheit to Celsius")
    print("2. Celsius to Fahrenheit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        fahrenheit = float(
            input("Enter the temperature in Fahrenheit: ")
        )

        celsius = utils.fahrenheit_to_celsius(
            fahrenheit
        )

        print(f"Celsius: {celsius:.1f}")

        if utils.is_freezing_celsius(celsius):
            print("That temperature is freezing or below.")

    elif choice == 2:
        celsius = float(
            input("Enter the temperature in Celsius: ")
        )

        fahrenheit = utils.celsius_to_fahrenheit(
            celsius
        )

        print(f"Fahrenheit: {fahrenheit:.1f}")

    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()