# python ./src/ch5/pt1/_00p1_global_constants.py
# THIS SCRIPT INTRODUCES GLOBAL CONSTANTS

# A global constant is created outside all functions.
#
# Python does not prevent a constant from being changed.
# Writing its name in ALL CAPITAL LETTERS tells programmers
# that the value should not be changed.

TAX_RATE = 0.0825


def main():
    price = float(input("Enter the item's price: $"))

    tax = calculate_tax(price)
    total = price + tax

    print(f"Price: ${price:.2f}")
    print(f"Tax:   ${tax:.2f}")
    print(f"Total: ${total:.2f}")


def calculate_tax(price):
    return price * TAX_RATE

if __name__ == "__main__":
    main()