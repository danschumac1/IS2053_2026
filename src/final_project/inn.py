# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
from game_utils import Player
from text import (
    INN_MESSAGE,
    VALID_INN_CHOICES,
    INN_REPEAT_MESSAGE,
)
from constants import INN_PRICE


def rest(player: Player):
    """
    Allow the player to visit the inn and restore their health.

    The function should:
    1. Display the inn menu and ask the player whether they want
       to rest or leave.
    2. Validate the player's choice.
    3. If the player chooses to rest:
       - Check whether they have enough gold.
       - Subtract the inn price from their gold.
       - Restore their health to full.
       - Display a message confirming that they rested.
    4. If the player does not have enough gold:
       - Display a message explaining that they cannot afford the inn.
       - Send the player out of the inn.
    5. If the player chooses to leave, exit the inn.
    6. Continue displaying the inn menu until the player leaves.

    Args:
        player: The Player object representing the current player.
    """
    pass