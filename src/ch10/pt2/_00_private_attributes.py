# python ./src/ch10/day2/_00_private_attributes.py
# THIS SCRIPT INTRODUCES ENCAPSULATION AND PRIVATE ATTRIBUTES


class Animal:
    def __init__(self, name, type_of_food, sound):
        self.__name = name
        self.__type_of_food = type_of_food
        self.__sound = sound

    def speak(self):
        return f"{self.__name} says {self.__sound}!"

    def favorite_food(self):
        return f"{self.__name} eats {self.__type_of_food}."


def main():
    dog = Animal("DOG", "dog food", "Woof")

    print(dog.speak())
    print(dog.favorite_food())

    print()

    # This creates a different public attribute.
    # It does not replace the private __sound attribute.
    dog.sound = "Meow"

    print("After dog.sound = 'Meow':")
    print(dog.speak())

    print()

    # This would cause an AttributeError:
    # print(dog.__sound)


if __name__ == "__main__":
    main()
