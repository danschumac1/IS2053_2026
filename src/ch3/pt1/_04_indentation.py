# INDENTATION DETERMINES WHICH STATEMENTS
# BELONG TO AN if OR else BLOCK

balance = float(input("Enter your account balance: "))


# indentation matters!
# THIS CODE HAS AN INDENTATION ERROR.
# UNCOMMENT IT DURING CLASS.

# if balance < 0:
# print("Your account is overdrawn.")

# WHAT IS THE DIFFERENCE BETWEEN THESE TWO EXAMPLES?
# EXAMPLE 1:
if balance < 0:
    print("Your account is overdrawn.")
    print("Please make a deposit.")

print("Current balance:", balance)

# EXAMPLE 2:
if balance < 0:
    print("Your account is overdrawn.")
    print("Please make a deposit.")
else:
    print("Current balance:", balance)