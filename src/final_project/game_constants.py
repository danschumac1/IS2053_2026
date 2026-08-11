###############################################
GREETING_MESSAGE="""\
Hello Traveler Welcome to the world of Ur. 
This is a land of shopping and fighting.
What shall we call you in this strange land?\n
"""
GREETING_REPEAT="""\
Sorry, names here must only contain numbers.
"""
###############################################
MAIN_SCREEN=f"""\
~PLAYERNAME~, What would you like to do?
Enter "1" for shopping
Enter "2" for fighting
Enter "3" for sleep
Or type "exit" you are done with this nonsense!
"""
VALID_MAIN_CHOICES=[
    "1",
    "2",
    "3",
    "exit"
    ]
###############################################
FIGHT_RUN_MESSAGE=f"""\
You find yourself in an intense battle with a ~ENEMYNAME~
You have ~HEALTH~ points of health.
What will you do?!
Enter "1" for fight
Enter "2" for run
"""
VALID_FIGHT_RUN_CHOICES=[
    "1",
    "2"
    ]
FIGHT_RUN_REPEAT_MESSAGE="""\
Sorry, please enter either "1" or "2".
"""
###############################################
RPS_MESSAGE=f"""\
You choose to stand your ground and fight
Enter "1" for Rock
Enter "2" for Paper
Enter "3" for Scissors
"""
VALID_RPS_CHOICES=[
    "1",
    "2",
    "3"
    ]
RPS_REPEAT_MESSAGE="""\
Sorry, please enter either "1", "2," or "3"."""
###############################################