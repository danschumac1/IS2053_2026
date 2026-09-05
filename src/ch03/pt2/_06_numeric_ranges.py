# python ./src/ch03/pt2/_06_numeric_ranges.py
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
score = int(input("Enter the score: "))

if score >= 70:
    result = "Pass"
else:
    result = "Fail"

print("Result:", result)

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
volume = int(input("Enter the volume level from 0 to 100: "))

if 0 <= volume <= 100:
    print("Valid volume level.")
else:
    print("The volume must be between 0 and 100.")

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
temperature = float(input("Enter the freezer temperature: "))

if temperature < -10 or temperature > 0:
    print("Warning: temperature is outside the safe range.")
else:
    print("Temperature is within the safe range.")

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # 
battery_level = int(input("Enter the battery percentage: "))

if battery_level < 0 or battery_level > 100:
    print("Invalid battery percentage.")
elif battery_level <= 20:
    print("Battery is low.")
elif battery_level <= 80:
    print("Battery level is normal.")
else:
    print("Battery is nearly full.")