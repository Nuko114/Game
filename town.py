# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

from text import (
    MAIN_SCREEN,
    VALID_MAIN_CHOICES,
    MAIN_REPEAT_MESSAGE
)

from game_utils import Player
import music
from achievements import display_achievements

# Start the menu song as soon as the game opens.
music.play_menu()


def display_stats(player: Player):
    """
    Display the player's current statistics and inventory.

    The function should display:
    - current gold
    - current health
    - minimum damage
    - maximum damage

    If at least one item is owned, display an INVENTORY heading
    followed by only the items whose ownership flags are True.
    If no items are owned, do not display the INVENTORY heading.
    Displaying information must not change any player attributes.

    The inventory should display each item the player currently owns:
    - Weighted Rock
    - Paper Armor
    - Sharpened Scissors
    - Crown of the Three Hands

    After displaying the player's information, pause until the
    player presses Enter.

    Args:
        player: The Player object representing the current player.
    """

    # Display the player's current stats.
    # HINT: Look at the attributes available in the Player class.
    print(f"Money:      {player.money}")
    print(f"Health:     {player.health}/{player.max_health}")
    print(f"Min Damage: {player.min_damage}")
    print(f"Max Damage: {player.max_damage}")

    # Only display INVENTORY if the player owns at least one item.
    #
    # HINT:
    # Use "or" to check the player's item attributes.
    if (player.has_weighted_rock or player.has_paper_armor or player.has_sharpened_scissors or player.has_crown
            or player.healing_potions > 0 or player.poison_potions > 0
            or player.has_iron_blade or player.has_war_hammer or player.has_shadow_dagger):
        print("\nINVENTORY:")

        # Check each item separately.
        # If the player owns it, display its name.

        if player.has_weighted_rock:
            print("- Weighted Rock")

        if player.has_paper_armor:
            print("- Paper Armor")

        if player.has_sharpened_scissors:
            print("- Sharpened Scissors")

        if player.has_iron_blade:
            equipped = " (equipped)" if player.equipped_weapon == "iron_blade" else ""
            print(f"- \033[95mIron Blade\033[0m{equipped}")

        if player.has_war_hammer:
            equipped = " (equipped)" if player.equipped_weapon == "war_hammer" else ""
            print(f"- War Hammer{equipped}")

        if player.has_shadow_dagger:
            equipped = " (equipped)" if player.equipped_weapon == "shadow_dagger" else ""
            print(f"- \033[95mShadow Dagger\033[0m{equipped}")

        if player.has_crown:
            print("- Crown of the Three Hands")

        if player.healing_potions > 0:
            print(f"- Healing Potion x{player.healing_potions}")

        if player.poison_potions > 0:
            print(f"- Poison Potion x{player.poison_potions}")
    # Display achievement progress.
    display_achievements(player)
    # Pause before returning to the town menu.
    input("\nPress Enter to continue...")


def chose_what_to_do(player: Player) -> str:
    """
    Display the main town menu and ask the player what they want to do.

    The function should:
    1. Display the player's current statistics and inventory using
       display_stats().
    2. Display the main menu.
    3. Include the player's name in the main menu message.
    4. Ask the player to choose an action.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.

    Returns:
        The validated choice as a string:
        - "1" for shopping
        - "2" for fighting
        - "3" for resting
        - "4" for the boss fight
        - "5" to save the game
        - "6" to load a saved game
        - "exit" for quitting
    """

    # Loop the menu song again if a fight stopped it.
    music.play_menu()

    # First, display the player's stats and inventory.
    display_stats(player)

    # MAIN_SCREEN contains the placeholder:
    # ~PLAYERNAME~
    #
    # Replace it with the player's actual name.
    #
    # HINT:
    # my_string.replace("old text", "new text")
    main_message = MAIN_SCREEN.replace("~PLAYERNAME~", player.name)

    # Display the menu and get the player's choice.
    print(main_message)
    game_state = input()

    # Validate the player's choice.
    while game_state not in VALID_MAIN_CHOICES:
        print(MAIN_REPEAT_MESSAGE)
        game_state = input()

    # Return the validated choice to game.py.
    return game_state