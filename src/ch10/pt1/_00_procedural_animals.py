# python ./src/ch10/day1/_00_procedural_animals.py
# THIS SCRIPT REPRESENTS ANIMALS WITHOUT USING CLASSES


def speak(name, sound):
    """Return a sentence showing the animal's sound."""
    return f"{name} says {sound}!"


def favorite_food(name, type_of_food):
    """Return a sentence showing the animal's favorite food."""
    return f"{name} eats {type_of_food}."


def main():
    # Each animal requires several separate variables.
    cat_name = "CAT"
    cat_food = "cat food"
    cat_sound = "Meow"

    dog_name = "DOG"
    dog_food = "dog food"
    dog_sound = "Woof"

    cow_name = "COW"
    cow_food = "grass"
    cow_sound = "Moo"

    print(speak(cat_name, cat_sound))
    print(favorite_food(cat_name, cat_food))

    print()

    print(speak(dog_name, dog_sound))
    print(favorite_food(dog_name, dog_food))

    print()

    print(speak(cow_name, cow_sound))
    print(favorite_food(cow_name, cow_food))

    print()
    print("Notice how the related data is stored in separate variables.")


if __name__ == "__main__":
    main()
