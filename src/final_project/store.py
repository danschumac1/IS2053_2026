# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
from game_utils import Player
from text import (
    STORE_MESSAGE,
    VALID_STORE_CHOICES,
    STORE_REPEAT_MESSAGE,
)
from constants import (
    ROCK_PRICE,
    ROCK_MIN_DAMAGE_BONUS,
    PAPER_PRICE,
    PAPER_MAX_HEALTH_BONUS,
    SCISSORS_PRICE,
    SCISSORS_MAX_DAMAGE_BONUS,
    CROWN_PRICE,
)


def shop(player: Player):
    """
    Allow the player to visit the store and purchase items.

    The function should:
    1. Display the store menu and ask the player what they want to buy.
    2. Validate the player's choice.
    3. Continue displaying the store menu until the player leaves
       or purchases the crown.

    The store contains the following items:

    Weighted Rock:
        - Costs ROCK_PRICE gold.
        - Can only be purchased once.
        - Increases the player's minimum damage by
          ROCK_MIN_DAMAGE_BONUS.

    Paper Armor:
        - Costs PAPER_PRICE gold.
        - Can only be purchased once.
        - Increases the player's maximum health by
          PAPER_MAX_HEALTH_BONUS.

    Sharpened Scissors:
        - Costs SCISSORS_PRICE gold.
        - Can only be purchased once.
        - Increases the player's maximum damage by
          SCISSORS_MAX_DAMAGE_BONUS.

    Crown of the Three Hands:
        - Costs CROWN_PRICE gold.
        - Purchasing the crown is the win condition for the game.
        - Set the player's crown status to True.
        - The player should immediately leave the store after
          purchasing the crown.

    For each purchase:
        - Check whether the player already owns the item when applicable.
        - Check whether the player has enough gold.
        - Subtract the item's price from the player's gold.
        - Update the player's inventory or statistics.
        - Display an appropriate message.

    If the player chooses to leave:
        - Exit the store and return to the main game.

    Args:
        player: The Player object representing the current player.
    """
    pass