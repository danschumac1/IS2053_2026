# python ./src/ch10/day1/_03_multiple_animal_objects.py
# THIS SCRIPT CREATES MULTIPLE OBJECTS FROM ONE CLASS


class Animal:
    def __init__(self, name, type_of_food, sound):
        self.name = name
        self.type_of_food = type_of_food
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def favorite_food(self):
        return f"{self.name} eats {self.type_of_food}."


def display_animal(animal):
    """Display information about one Animal object."""
    print(animal.speak())
    print(animal.favorite_food())


def main():
    cat = Animal("CAT", "cat food", "Meow")
    dog = Animal("DOG", "dog food", "Woof")
    cow = Animal("COW", "grass", "Moo")

    animals = [cat, dog, cow]

    # The same loop works with every Animal object.
    for animal in animals:
        display_animal(animal)
        print()

    # Each object has its own independent attributes.
    dog.sound = "Bark"

    print("After changing only the dog's sound:")
    print(cat.speak())
    print(dog.speak())
    print(cow.speak())


if __name__ == "__main__":
    main()
