# ICE 2.1
# Run with:
# python ./src/ch2/pt1/ICE_2p1.py

# 1. Print these exactly.
print("Hello!")
print("That is Dan's Notebook")
print('What does "rizz" mean?')
print('''He said "I don't care."''')


# 2.a Create one str, int, float, and bool variable.
my_str = "Hello, world!"
my_int = 42
my_float = 3.14
my_bool = True

# 2.b Print each value and its type.
print(my_str, type(my_str))
print(my_int, type(my_int))
print(my_float, type(my_float))
print(my_bool, type(my_bool))


# 3.a Ask the user for two whole numbers.
num_1 = input("Enter the first whole number: ")
num_2 = input("Enter the second whole number: ")

# 3.b Convert both to int and add them.
num_1 = int(num_1)
num_2 = int(num_2)
result = num_1 + num_2

# 3.c Print the result.
print("The sum is:", result)