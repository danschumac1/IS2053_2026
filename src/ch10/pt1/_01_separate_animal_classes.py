# python ./src/ch10/day1/_01_separate_animal_classes.py
# THIS SCRIPT USES A SEPARATE CLASS FOR EACH TYPE OF ANIMAL


class Cat:
    def __init__(self):
        self.name = "CAT"
        self.type_of_food = "cat food"
        self.sound = "Meow"

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def favorite_food(self):
        return f"{self.name} eats {self.type_of_food}."


class Dog:
    def __init__(self):
        self.name = "DOG"
        self.type_of_food = "dog food"
        self.sound = "Woof"

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def favorite_food(self):
        return f"{self.name} eats {self.type_of_food}."


class Cow:
    def __init__(self):
        self.name = "COW"
        self.type_of_food = "grass"
        self.sound = "Moo"

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def favorite_food(self):
        return f"{self.name} eats {self.type_of_food}."


def main():
    cat = Cat()
    dog = Dog()
    cow = Cow()

    print(cat.speak())
    print(dog.favorite_food())
    print(f"Cow likes to eat: {cow.type_of_food}")

    print()
    print("What code is repeated across these three classes?")


if __name__ == "__main__":
    main()
