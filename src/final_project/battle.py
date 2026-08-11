
import random
from game_utils import Player, Enemy
from game_constants import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
)

rps_map = {
    1: "Rock",
    2: "Paper",
    3: "Scissors",
}

rts_outcome_map = {
    1: "You win the RPS",
    2: "You lose the RPS",
    3: "This round was a draw"
}

def determine_rps_winner(player_rps_choice:int, enemy_rts_choice:int) -> int:
    if player_rps_choice == enemy_rts_choice:
        return 3 # draw
    elif player_rps_choice < enemy_rts_choice or (player_rps_choice == 3 and enemy_rts_choice == 1):
        return 1 # player wins
    else:
        return 2 # enemy wins

def rps(player:Player, enemy:Enemy) -> int:
    player_rps_choice = input(RPS_MESSAGE)
    while player_rps_choice not in VALID_RPS_CHOICES:
        player_rps_choice = input(RPS_REPEAT_MESSAGE)

    # safely convert 1,2, or 3 to integer.
    try:
        player_rps_choice = int(player_rps_choice)
    except TypeError:
        print(f"COULDN'T CONVERT {player_rps_choice} to int exiting game!")
        exit() # TODO, remove later.

    enemy_rps_choice = enemy.rps_choice()
    rts_outcome = determine_rps_winner(player_rps_choice, enemy_rps_choice)
    return rts_outcome_map # 1 for player win, 2 for enemy  win, 3 for draw
    

    


def battle(player:Player):
    enemy = Enemy("Clarg'ar", 6)
    fight_continues = True
    while fight_continues:
        fight_run_choice = input(FIGHT_RUN_MESSAGE)
        while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:
            fight_run_choice = input(FIGHT_RUN_REPEAT_MESSAGE)
            if fight_run_choice == "1":
                rps()
            elif fight_run_choice == "2":
                print()
                fight_continues = False

            defeated = player.check_defeated()
            victorious = player.check_victory()
            if defeated:
                print("Your health has reached zero! You lose! Exiting game")
                fight_continues = False
                exit() # TODO maybe a better way. 
            if victorious:
                fight_continues = False
                print(f"You have slain the {enemy.name}!")
                gold = random.randint(5,10)
                print(f"You gain {gold} gold!")
                player.money += gold
                break

            
        player_rps_choice = input(RPS_MESSAGE)
