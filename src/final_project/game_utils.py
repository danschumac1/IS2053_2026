import random

class Player:
    def __init__(self, name:str, health:int, money:int):
        self.name = name
        self.health = health
        self.money = money
        self.victorious = False
        self.defeated = False

    def check_victory(self, enemy_health:int):
        if self.check_defeat:
            return False
        if enemy_health <=0:
            return True
        else:
            return False

    def check_defeated(self):
        if self.health <=0:
            return True  # defeated
        else:
            return False # still kicking

class Enemy:
    def __init__(self, name:str, health:int):
        self.name = name
        self.health = health
    def rps_choice(self):
        return random.randint(1,3)