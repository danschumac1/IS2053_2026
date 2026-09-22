# python ./src/ch06/_05_try_except_basics.py
# THIS SCRIPT INTRODUCES try AND except


def main():
    # Exceptions are runtime errors.
    # try contains code that might fail.
    # except handles a specific type of error.

    try:
        hours = float(input("Enter hours worked: "))
        hourly_rate = float(input("Enter hourly rate: $"))

        gross_pay = hours * hourly_rate

        print(f"Gross pay: ${gross_pay:.2f}")

    except ValueError:
        print("Hours and hourly rate must be numbers.")

    print()
    print("The program is still running.")


if __name__ == "__main__":
    main()
