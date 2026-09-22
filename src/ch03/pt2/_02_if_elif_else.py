# python ./src/ch03/pt2/_02_if_elif_else.py
# THIS SCRIPT INTRODUCES if-elif-else
# ONLY THE FIRST TRUE BRANCH WILL RUN

hours_of_sleep = float(input("How many hours did you sleep? "))

if hours_of_sleep >= 9:
    print("You got plenty of sleep.")
elif hours_of_sleep >= 7:
    print("You got a healthy amount of sleep.")
elif hours_of_sleep >= 5:
    print("You may feel tired today.")
else:
    print("You probably need more sleep.")



# DETERMINE A PLAYER'S RANK

points = int(input("Enter the player's total points: "))

if points >= 1000:
    rank = "Diamond"
elif points >= 750:
    rank = "Gold"
elif points >= 500:
    rank = "Silver"
elif points >= 250:
    rank = "Bronze"
else:
    rank = "Beginner"

print("Player rank:", rank)