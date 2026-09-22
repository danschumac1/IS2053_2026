# python ./src/ch03/pt2/_05_conditional_expressions.py
# Traditional way
score = int(input("Enter the score: "))

if score >= 70:
    result = "Pass"
else:
    result = "Fail"

print("Result:", result)

# Conditional expression way (shorthand if-else)
score = int(input("Enter the score: "))
result = "Pass" if score >= 70 else "Fail"
print("Result:", result)