# THIS MODULE DEFINES THE Animal CLASS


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

    def __str__(self):
        return (
            f"Name: {self.__name}\n"
            f"Favorite food: {self.__type_of_food}\n"
            f"Sound: {self.__sound}"
        )
