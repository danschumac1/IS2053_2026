# python ./src/ch10/day1/_02_one_animal_class.py
# THIS SCRIPT REPLACES THREE REPETITIVE CLASSES WITH ONE REUSABLE CLASS


class Animal:
    def __init__(self, name, type_of_food, sound):
        # __init__ gives each new object its starting attributes.
        self.name = name
        self.type_of_food = type_of_food
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def favorite_food(self):
        return f"{self.name} eats {self.type_of_food}."


def main():
    # Each call creates a separate Animal object.
    cat = Animal("CAT", "cat food", "Meow")
    dog = Animal("DOG", "dog food", "Woof")
    cow = Animal("COW", "grass", "Moo")

    print(cat.speak())
    print(cat.favorite_food())

    print()

    print(dog.speak())
    print(dog.favorite_food())

    print()

    print(cow.speak())
    print(cow.favorite_food())


if __name__ == "__main__":
    main()
