# python ./src/ch02/pt2/_04_advanced_print.py
# THIS SCRIPT INTRODUCES MORE print() OPTIONS

# By default, print() ends with a newline.
print("Loading")
print("Complete")


# The end argument changes what comes after the output.
print("Loading", end="...")
print("Complete")


# The sep argument changes what appears between values.
print("2026", "08", "27", sep="-")
print("src", "ch2", "pt2", sep="/")


# Escape characters create special output.
print("First line\nSecond line")
print("Name\tScore")
print("Dan\t95")
print("Paige\t100")

print("He said, \"Python is fun.\"")
print("C:\\Users\\Daniel\\Documents")