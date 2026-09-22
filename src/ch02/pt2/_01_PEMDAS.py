# python ./src/ch02/pt2/_01_PEMDAS.py
# THIS SCRIPT INTRODUCES OPERATOR PRECEDENCE

result_1 = 4 + 3 * 2
result_2 = (4 + 3) * 2

print("Without parentheses:", result_1)
print("With parentheses:", result_2)


# Python performs exponentiation before multiplication.
result_3 = 2 * 3 ** 2
result_4 = (2 * 3) ** 2

print("Exponent first:", result_3)
print("Parentheses first:", result_4)


# Predict the result before running this line.
final_result = 20 - 6 / 2 + 3

print("Final result:", final_result)