# python ./final_project/game.py
# ============================================================
# Game entry point
# ============================================================
#
# This file controls the overall flow of the game.
# Run the completed game with:
# python game.py
# ============================================================
import sys
from game_utils import Player, save_game, load_game, save_exists
from greet import initialize_player
from town import chose_what_to_do
from store import shop
from inn import rest
from battle_ground import battle
from battle_ground import boss_battle


def you_win(player: Player):
    print(f"\nCongratulations, {player.name}!")
    print("You obtained the Crown of the Three Hands!")
    print("You win the game!")
    input("Press Enter to exit...")
    sys.exit()


def main():
    player = None

    # Offer to load an existing save at startup
    if save_exists():
        print("A saved game was found.")
        print('Enter "1" to load your saved game')
        print('Enter "2" to start a new game')
        choice = input().strip()
        while choice not in ("1", "2"):
            print('Please enter "1" to load or "2" to start new.')
            choice = input().strip()
        if choice == "1":
            player = load_game()
            if player is None:
                print("Could not load the save file. Starting a new game instead.")
            else:
                print(f"Welcome back, {player.name}!")
                input("Press Enter to continue...")

    if player is None:
        player = initialize_player()

    while not player.has_crown:
        game_state = chose_what_to_do(player)

        if game_state == "1":
            shop(player)

        elif game_state == "2":
            battle(player)

        elif game_state == "3":
            rest(player)

        elif game_state == "4":
            boss_battle(player)

        elif game_state == "5":
            if save_game(player):
                print("Game saved successfully!")
            else:
                print("Failed to save the game.")
            input("Press Enter to continue...")

        elif game_state == "6":
            loaded = load_game()
            if loaded is None:
                print("No valid save file found.")
            else:
                player = loaded
                print(f"Loaded save for {player.name}.")
            input("Press Enter to continue...")

        elif game_state == "exit":
            print("Thanks for playing. Sorry to see you leave!")
            input("Press Enter to exit...")
            sys.exit()

    you_win(player)


if __name__ == "__main__":
    main()