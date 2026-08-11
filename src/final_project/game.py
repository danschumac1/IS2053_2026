# python ./final_project/game.py
from game_utils import Player






def check_name_validity(player_name:str) -> bool:
    return True if player_name.isalpha() else False

def shop():
    pass


def main():
    # Get Player's Name
    player_name = input(GREETING_MESSAGE)
    
    is_name_valid = check_name_validity(player_name)
    while not is_name_valid:
        player_name = input(GREETING_REPEAT)
        is_name_valid = check_name_validity(player_name)

    # initialize the player now that we have their name
    player = Player()

    # ask player if they want to battle, shop, or quit
    game_state = ""
    while game_state != "exit":
        game_state = input(MAIN_SCREEN.replace("~PLAYERNAME~", player_name))

        if game_state not in VALID_MAIN_CHOICES:
            print("Sorry, please enter a number 1, 2 or 3.")
            continue
        
        if game_state == "1":
            shop()

        elif game_state == "2":
            battle()

    # if they choose battle, they play rock paper scissors. 

if __name__=="__main__":
    main()