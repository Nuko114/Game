# ============================================================
# STUDENT IMPLEMENTATION FILE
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
    HEALING_POTION_PRICE,
    POISON_POTION_PRICE,
    CROWN_PRICE,
)


def shop(player: Player):
    """Allow the player to visit the store and purchase items."""

    still_shopping = True

    while still_shopping:
        print(STORE_MESSAGE)
        choice = input()

        while choice not in VALID_STORE_CHOICES:
            print(STORE_REPEAT_MESSAGE)
            choice = input()

        if choice == "1":
            if player.has_weighted_rock:
                print("You already own a Weighted Rock!")
            elif player.money >= ROCK_PRICE:
                player.pay_gold(ROCK_PRICE)
                player.has_weighted_rock = True
                player.update_min_dmg(ROCK_MIN_DAMAGE_BONUS)
                print("You bought a Weighted Rock!")
                print(f"Your minimum damage has increased to {player.min_damage}.")
            else:
                print("You do not have enough gold.")

        elif choice == "2":
            if player.has_paper_armor:
                print("You already own Paper Armor!")
            elif player.money >= PAPER_PRICE:
                player.pay_gold(PAPER_PRICE)
                player.has_paper_armor = True
                player.update_max_health(PAPER_MAX_HEALTH_BONUS)
                print("You bought Paper Armor!")
                print(f"Your max health has increased to {player.max_health}.")
            else:
                print("You do not have enough gold.")

        elif choice == "3":
            if player.has_sharpened_scissors:
                print("You already own Sharpened Scissors!")
            elif player.money >= SCISSORS_PRICE:
                player.pay_gold(SCISSORS_PRICE)
                player.has_sharpened_scissors = True
                player.update_max_dmg(SCISSORS_MAX_DAMAGE_BONUS)
                print("You bought Sharpened Scissors!")
                print(f"Your maximum damage has increased to {player.max_damage}.")
            else:
                print("You do not have enough gold.")

        elif choice == "4":
            if player.money >= HEALING_POTION_PRICE:
                player.pay_gold(HEALING_POTION_PRICE)
                player.healing_potions += 1
                print("You bought a Healing Potion!")
                print(f"You now have {player.healing_potions} Healing Potion(s).")
            else:
                print("You do not have enough gold.")

        elif choice == "5":
            if player.money >= POISON_POTION_PRICE:
                player.pay_gold(POISON_POTION_PRICE)
                player.poison_potions += 1
                print("You bought a Poison Potion!")
                print(f"You now have {player.poison_potions} Poison Potion(s).")
            else:
                print("You do not have enough gold.")

        elif choice == "6":
            if player.has_crown:
                print("You already have the Crown of the Three Hands!")
            elif player.money >= CROWN_PRICE:
                player.pay_gold(CROWN_PRICE)
                player.has_crown = True
                print("You bought the Crown of the Three Hands!")
                print("You now possess the legendary prize of Rock, Paper, Scissors!")
                still_shopping = False
            else:
                print("You do not have enough gold.")

        elif choice == "7":
            print("You left the shop.")
            still_shopping = False

        if still_shopping:
            input("Press Enter to continue...")
