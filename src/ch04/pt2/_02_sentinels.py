# python ./src/ch04/pt2/_02_sentinels.py
# THIS SCRIPT INTRODUCES SENTINELS

# A sentinel is a special value that tells a loop to stop.
# The sentinel should be a value that cannot be mistaken for normal data.

SENTINEL = -1

total_miles = 0.0

miles = float(
    input("Enter miles traveled, or -1 to finish: ")
)

while miles != SENTINEL:
    total_miles += miles

    miles = float(
        input("Enter miles traveled, or -1 to finish: ")
    )

print(f"Total miles traveled: {total_miles:.1f}")


print()


# The sentinel must not be processed as normal data.

total_scores = 0
number_of_scores = 0

score = int(input("Enter a test score, or -1 to finish: "))

while score != SENTINEL:
    total_scores += score
    number_of_scores += 1

    score = int(input("Enter a test score, or -1 to finish: "))

if number_of_scores > 0:
    average = total_scores / number_of_scores
    print(f"Average score: {average:.1f}")
else:
    print("No scores were entered.")