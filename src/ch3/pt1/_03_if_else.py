# THIS SCRIPT INTRODUCES THE if-else STATEMENT

age = int(input("Enter your age: "))

if age >= 18:
    print("You may register for the adult tournament.")
else:
    print("You must register for the youth tournament.")

print("Registration check complete.")


# DETERMINE WHETHER A PLAYER REACHED A GOAL
points = int(input("Enter the player's points: "))
goal = 50

if points >= goal:
    print("Goal reached!")
else:
    points_needed = goal - points
    print("Goal not reached.")
    print("Points still needed:", points_needed)