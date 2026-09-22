# python ./src/ch10/day2/_02_objects_as_arguments.py
# THIS SCRIPT PASSES OBJECTS TO FUNCTIONS


class Animal:
    def __init__(self, name, type_of_food, sound):
        self.__name = name
        self.__type_of_food = type_of_food
        self.__sound = sound

    def get_name(self):
        return self.__name

    def set_sound(self, sound):
        if sound.strip() != "":
            self.__sound = sound

    def speak(self):
        return f"{self.__name} says {self.__sound}!"

    def favorite_food(self):
        return f"{self.__name} eats {self.__type_of_food}."


def introduce_animal(animal):
    """Accept and display one Animal object."""
    print(animal.speak())
    print(animal.favorite_food())


def teach_new_sound(animal, new_sound):
    """Change the Animal object passed into the function."""
    animal.set_sound(new_sound)


def main():
    dog = Animal("DOG", "dog food", "Woof")

    print("Before passing the object to a function:")
    introduce_animal(dog)

    print()

    teach_new_sound(dog, "Bark")

    print("After the function changes the object:")
    introduce_animal(dog)


if __name__ == "__main__":
    main()
