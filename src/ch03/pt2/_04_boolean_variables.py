# python ./src/ch03/pt2/_04_boolean_variables.py
# THIS SCRIPT INTRODUCES BOOLEAN VARIABLES
# BOOLEAN VARIABLES STORE True OR False

lights_are_on = False
door_is_locked = True

print("Lights are on:", lights_are_on)
print("Door is locked:", door_is_locked)


if door_is_locked:
    print("The building is secure.")

if not lights_are_on:
    print("The lights should be turned on.")


# A BOOLEAN VARIABLE CAN STORE THE RESULT OF A COMPARISON.

temperature = float(input("Enter the computer temperature: "))

computer_is_hot = temperature >= 85

print("Computer is hot:", computer_is_hot)

if computer_is_hot:
    print("Turn on the cooling fan.")
else:
    print("The temperature is acceptable.")