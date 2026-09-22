# python ./src/ch10/day2/_01_accessors_and_mutators.py
# THIS SCRIPT INTRODUCES ACCESSOR AND MUTATOR METHODS


class Animal:
    def __init__(self, name, type_of_food, sound):
        self.__name = name
        self.__type_of_food = type_of_food
        self.__sound = sound

    # Accessor methods return attribute values.
    def get_name(self):
        return self.__name

    def get_type_of_food(self):
        return self.__type_of_food

    def get_sound(self):
        return self.__sound

    # Mutator methods change attribute values.
    def set_name(self, name):
        if name.strip() != "":
            self.__name = name
        else:
            print("The name cannot be empty.")

    def set_type_of_food(self, type_of_food):
        if type_of_food.strip() != "":
            self.__type_of_food = type_of_food
        else:
            print("The food cannot be empty.")

    def set_sound(self, sound):
        if sound.strip() != "":
            self.__sound = sound
        else:
            print("The sound cannot be empty.")

    def speak(self):
        return f"{self.__name} says {self.__sound}!"

    def favorite_food(self):
        return f"{self.__name} eats {self.__type_of_food}."


def main():
    dog = Animal("DOG", "dog food", "Woof")

    print("Original values:")
    print("Name:", dog.get_name())
    print("Food:", dog.get_type_of_food())
    print("Sound:", dog.get_sound())

    print()

    dog.set_name("BUDDY")
    dog.set_sound("Bark")

    print("Updated values:")
    print(dog.speak())
    print(dog.favorite_food())

    print()

    # The mutator controls whether the value is accepted.
    dog.set_name("")


if __name__ == "__main__":
    main()
