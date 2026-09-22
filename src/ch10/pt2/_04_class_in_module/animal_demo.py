# python ./src/ch10/day2/_04_class_in_module/animal_demo.py
# THIS SCRIPT IMPORTS AND USES THE Animal CLASS


from animal import Animal


def main():
    animals = [
        Animal("CAT", "cat food", "Meow"),
        Animal("DOG", "dog food", "Woof"),
        Animal("COW", "grass", "Moo"),
    ]

    for animal in animals:
        print(animal)
        print(animal.speak())
        print()


if __name__ == "__main__":
    main()
