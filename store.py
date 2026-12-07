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
    IRON_BLADE_PRICE,
    WAR_HAMMER_PRICE,
    SHADOW_DAGGER_PRICE,
    VITALITY_TONIC_PRICE,
    VITALITY_TONIC_BONUS,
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
            if player.has_iron_blade:
                print("You already own an Iron Blade!")
            elif player.money >= IRON_BLADE_PRICE:
                player.pay_gold(IRON_BLADE_PRICE)
                player.has_iron_blade = True
                print("\033[95mYou bought an Iron Blade!\033[0m")
                print("This slashing weapon can inflict Bleed on enemies.")
            else:
                print("You do not have enough gold.")

        elif choice == "7":
            if player.has_war_hammer:
                print("You already own a War Hammer!")
            elif player.money >= WAR_HAMMER_PRICE:
                player.pay_gold(WAR_HAMMER_PRICE)
                player.has_war_hammer = True
                print("You bought a War Hammer!")
                print("This blunt weapon hits harder.")
            else:
                print("You do not have enough gold.")

        elif choice == "8":
            if player.has_shadow_dagger:
                print("You already own a Shadow Dagger!")
            elif player.money >= SHADOW_DAGGER_PRICE:
                player.pay_gold(SHADOW_DAGGER_PRICE)
                player.has_shadow_dagger = True
                print("\033[95mYou bought a Shadow Dagger!\033[0m")
                print("This special weapon increases your minimum damage.")
            else:
                print("You do not have enough gold.")

        elif choice == "9":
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

        elif choice == "10":
            # Vault: requires the 3 digits given by the bosses (in order)
            if player.vault_unlocked:
                print("You have already unlocked the vault.")
            elif len(player.boss_codes) < 3:
                print("The vault is sealed. You need three numbers from the bosses.")
                print(f"You currently have {len(player.boss_codes)} of 3 numbers.")
            else:
                print("The vault stands before you. Enter the 3-digit code:")
                code_input = input().strip()
                correct_code = "".join(str(d) for d in player.boss_codes)
                if code_input == correct_code:
                    player.money += 1_000_000
                    player.vault_unlocked = True
                    print("The vault opens with a heavy click!")
                    print("Inside you find a mountain of gold!")
                    print("You received 1,000,000 gold!")
                    print(f"You now have {player.money} gold.")
                else:
                    print("Incorrect code. The vault remains locked.")

        elif choice == "11":
            # Vitality Tonic: repeatable permanent max-health increase
            if player.money >= VITALITY_TONIC_PRICE:
                player.pay_gold(VITALITY_TONIC_PRICE)
                player.update_max_health(VITALITY_TONIC_BONUS)
                print("You drank a Vitality Tonic!")
                print(
                    f"Your maximum health increased by {VITALITY_TONIC_BONUS} "
                    f"and is now {player.max_health}."
                )
            else:
                print("You do not have enough gold.")

        elif choice == "12":
            print("You left the shop.")
            still_shopping = False

        if still_shopping:
            input("Press Enter to continue...")
