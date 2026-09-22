# python ./src/ch10/day2/_05_animal_shelter.py
# THIS SCRIPT COMBINES CLASSES, FUNCTIONS, LISTS, LOOPS, AND INPUT


class Animal:
    def __init__(self, name, species, type_of_food, sound):
        self.__name = name
        self.__species = species
        self.__type_of_food = type_of_food
        self.__sound = sound

    def get_name(self):
        return self.__name

    def get_species(self):
        return self.__species

    def speak(self):
        return f"{self.__name} says {self.__sound}!"

    def favorite_food(self):
        return f"{self.__name} eats {self.__type_of_food}."

    def __str__(self):
        return (
            f"Name: {self.__name}\n"
            f"Species: {self.__species}\n"
            f"Favorite food: {self.__type_of_food}\n"
            f"Sound: {self.__sound}"
        )


def display_menu():
    """Display the shelter menu."""
    print()
    print("Animal Shelter")
    print("1. Add an animal")
    print("2. Display all animals")
    print("3. Search for an animal")
    print("4. Quit")


def add_animal(animals):
    """Create a new Animal object and add it to the list."""
    name = input("Enter the animal's name: ").strip()
    species = input("Enter the species: ").strip()
    type_of_food = input("Enter the favorite food: ").strip()
    sound = input("Enter the sound: ").strip()

    animal = Animal(name, species, type_of_food, sound)
    animals.append(animal)

    print(f"{name} was added to the shelter.")


def display_animals(animals):
    """Display every animal in the shelter."""
    if not animals:
        print("The shelter is empty.")
        return

    for animal in animals:
        print()
        print(animal)


def search_for_animal(animals):
    """Search for an animal by name."""
    search_name = input("Enter the animal's name: ").strip()

    for animal in animals:
        if animal.get_name().lower() == search_name.lower():
            print()
            print(animal)
            print(animal.speak())
            return

    print("That animal was not found.")


def main():
    animals = [
        Animal("Mittens", "cat", "cat food", "Meow"),
        Animal("Buddy", "dog", "dog food", "Woof"),
    ]

    choice = ""

    while choice != "4":
        display_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_animal(animals)
        elif choice == "2":
            display_animals(animals)
        elif choice == "3":
            search_for_animal(animals)
        elif choice == "4":
            print("Goodbye!")
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
