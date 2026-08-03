# THIS FILE IS A CUSTOM MODULE.
#
# It contains related temperature functions.
#
# This file does not ask for input.
# It does not call the functions itself.
#
# Another Python file will import and use these functions.


def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius


def celsius_to_fahrenheit(celsius):
    fahrenheit = celsius * 9 / 5 + 32
    return fahrenheit


def is_freezing_celsius(celsius):
    return celsius <= 0