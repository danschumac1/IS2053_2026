# python ./src/ch10/day2/_03_objects_in_lists.py
# THIS SCRIPT STORES OBJECTS IN A LIST


class Animal:
    def __init__(self, name, type_of_food, sound):
        self.__name = name
        self.__type_of_food = type_of_food
        self.__sound = sound

    def get_name(self):
        return self.__name

    def speak(self):
        return f"{self.__name} says {self.__sound}!"

    def favorite_food(self):
        return f"{self.__name} eats {self.__type_of_food}."


def display_animals(animals):
    """Display every Animal object in a list."""
    for animal in animals:
        print(animal.speak())
        print(animal.favorite_food())
        print()


def find_animal(animals, search_name):
    """Return the matching Animal object or None."""
    for animal in animals:
        if animal.get_name().lower() == search_name.lower():
            return animal

    return None


def main():
    animals = [
        Animal("CAT", "cat food", "Meow"),
        Animal("DOG", "dog food", "Woof"),
        Animal("COW", "grass", "Moo"),
    ]

    print("All animals:")
    display_animals(animals)

    search_name = input("Enter an animal name to search for: ")

    found_animal = find_animal(animals, search_name)

    if found_animal is None:
        print("That animal was not found.")
    else:
        print(found_animal.speak())
        print(found_animal.favorite_food())


if __name__ == "__main__":
    main()
