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

    # Keep displaying the store until the player chooses to leave
    # or purchases the crown.
    still_shopping = True

    while still_shopping:

        # Ask the player what they would like to buy.
        player_store_choice = ...

        # Validate the player's choice.
        while ...:
            player_store_choice = ...

        # ----------------------------------------------------
        # CHOICE 1: WEIGHTED ROCK
        # ----------------------------------------------------
        if ...:

            # First, check whether the player already owns it.
            if ...:
                print("You already own a Weighted Rock!")

            # Otherwise, check whether the player can afford it.
            elif ...:

                # Subtract the price from the player's money.
                # HINT: Look at the Player methods in game_utils.py.
                ...

                # Mark the item as owned.
                player.has_weighted_rock = ...

                # Apply the minimum-damage bonus.
                # HINT: Look at the Player methods in game_utils.py.
                ...

                print("You bought a Weighted Rock!")
                print(
                    f"Your minimum damage has increased to "
                    f"{player.min_damage}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 2: PAPER ARMOR
        # ----------------------------------------------------
        elif ...:

            if ...:
                print("You already own Paper Armor!")

            elif ...:

                # Pay for the item.
                ...

                # Mark the item as owned.
                player.has_paper_armor = ...

                # Apply the maximum-health bonus.
                ...

                print("You bought Paper Armor!")
                print(
                    f"Your max health has increased to "
                    f"{player.max_health}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 3: SHARPENED SCISSORS
        # ----------------------------------------------------
        elif ...:

            if ...:
                print("You already own Sharpened Scissors!")

            elif ...:

                # Pay for the item.
                ...

                # Mark the item as owned.
                player.has_sharpened_scissors = ...

                # Apply the maximum-damage bonus.
                ...

                print("You bought Sharpened Scissors!")
                print(
                    f"Your maximum damage has increased to "
                    f"{player.max_damage}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 4: CROWN OF THE THREE HANDS
        # ----------------------------------------------------
        elif ...:

            # Check whether the player already owns the crown.
            if ...:
                print("You already have the Crown of the Three Hands!")

            # Otherwise, check whether the player can afford it.
            elif ...:

                # Pay for the crown.
                ...

                # The crown is the game's win condition.
                player.has_crown = ...

                print("You bought the Crown of the Three Hands!")
                print(
                    "You now possess the legendary prize of "
                    "Rock, Paper, Scissors!"
                )

                # Leave the store immediately after purchasing it.
                # We do this because it is the win condition of our game.
                still_shopping = ...

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 5: LEAVE
        # ----------------------------------------------------
        elif ...:
            print("You leave the shop.")
            still_shopping = ...

        # Pause only if the player is staying in the store.
        if still_shopping:
            input("Press Enter to continue...")