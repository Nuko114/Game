# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
import sys
import random

from game_utils import Player, Enemy
import music
from achievements import record_victory
from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
)
from constants import (
    RPS_MAP,
    HEALING_POTION_HEAL,
    POISON_POTION_DAMAGE,
    POISON_POTION_ROUNDS,
    BOSS_REGULAR_REWARD_LOW,
    BOSS_REGULAR_REWARD_HIGH,
    FINAL_BOSS_REWARD_LOW,
    FINAL_BOSS_REWARD_HIGH,
    BOSS_HEALTH_REQUIREMENTS,
    BLEED_DAMAGE,
    BLEED_ROUNDS,
)


#######################################################
# HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player,
    enemy: Enemy
) -> tuple[bool, str]:
    """
    Check whether the battle has ended.

    The battle is over when either:
    - the enemy's health is 0 or less
    - the player's health is 0 or less

    Returns:
        A tuple containing:
        - a Boolean indicating whether the fight is over
        - a string identifying the winner

        The winner should be:
        - "player" if the enemy has been defeated
        - "enemy" if the player has been defeated
        - an empty string if the battle is still continuing
    """

    # Start by assuming the fight is still going.
    fights_over = False
    winner = ""

    # If the enemy has no health left,
    # the player won.
    # HINT: look at what attributes the enemy has
    if enemy.health <= 0:
        fights_over = True
        winner = "player"

    # Otherwise, if the player has no health left,
    # the enemy won.
    # HINT: look at what attributes the player has
    elif player.health <= 0:
        fights_over = True
        winner = "enemy"

    # Return BOTH values as a tuple.
    return fights_over, winner


def fight_or_run(player: Player, enemy: Enemy) -> str:
    """
    Ask the player whether they want to fight or run.

    The function should:
    1. Display the fight-or-run message.
    2. Include the enemy's name in the message.
    3. Include the player's current health in the message.
    4. Ask the player to choose whether to fight or run.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        The player's validated fight-or-run choice as a string.
    """

    # Start with the provided fight message.
    fight_message = FIGHT_RUN_MESSAGE

    # Replace the placeholders in the message.
    #
    # HINT: look at the fight_run_message
    # Replace ~ENEMYNAME~ with the enemy's name.
    # Replace ~HEALTH~ with the player's current health as a string.
    # my_string.replace("old text", "new text")
    fight_message = fight_message.replace("~ENEMYNAME~", enemy.name)
    fight_message = fight_message.replace("~HEALTH~", str(player.health))
    print(fight_message)

    # Ask the player whether they want to fight or run.
    fight_run_choice = input()

    # Validate the player's choice.
    while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:
        print(FIGHT_RUN_REPEAT_MESSAGE)
        fight_run_choice = input()

    return fight_run_choice


def determine_rps_winner(
    player_rps_choice: int,
    enemy_rps_choice: int
) -> int:
    """
    Determine the winner of one Rock-Paper-Scissors round.

    The choices use the following values:
    - 1 = Rock
    - 2 = Paper
    - 3 = Scissors

    The function should:
    1. Display the player's choice.
    2. Display the enemy's choice.
    3. Determine whether the player wins, loses, or draws.
    4. Display an appropriate message describing the result.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
        note we are returning integers not strings.
    """

    # RPS_MAP converts the numbers 1, 2, and 3
    # into the words Rock, Paper, and Scissors.
    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {player_choice_text}")
    print(f"They picked: {enemy_choice_text}")
    print()

    # If both choices are the same, it is a draw.
    if player_rps_choice == enemy_rps_choice:
        print(f"You both chose {player_choice_text}")
        return 3

    # Otherwise, check all three ways the player can win.
    elif (
        # Rock beats Scissors
        (player_rps_choice == 1 and enemy_rps_choice == 3)
        or
        # Paper beats Rock
        (player_rps_choice == 2 and enemy_rps_choice == 1)
        or
        # Scissors beat Paper
        (player_rps_choice == 3 and enemy_rps_choice == 2)
    ):
        print(
            f"You win! {player_choice_text} "
            f"beats {enemy_choice_text}"
        )
        return 1

    # If it was not a draw and the player did not win,
    # the enemy must have won.
    else:
        print(
            f"You lose! {enemy_choice_text} "
            f"beats {player_choice_text}"
        )
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player,
    enemy: Enemy
):
    """
    Apply damage based on the result of a Rock-Paper-Scissors round.

    If the player wins:
    - Generate a random amount of damage between the player's
      minimum and maximum damage.
    - Apply that damage to the enemy.
    - Display the amount of damage dealt.

    If the enemy wins:
    - Generate a random amount of damage between the enemy's
      minimum and maximum damage.
    - Apply that damage to the player.
    - Display the amount of damage taken.

    If the round is a draw:
    - No damage should be dealt.

    Args:
        rps_outcome: The result of the Rock-Paper-Scissors round.
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.
    """

    # Outcome 1 means the player won the RPS round.
    # HINT: rps_outcome is an integer: 1 = player wins, 2 = enemy wins, 3 = draw.
    if rps_outcome == 1:

        # Generate damage using the player's damage range.
        dmg_amount = random.randint(
            player.min_damage,
            player.max_damage
        )

        print(f"You deal {dmg_amount} damage to the enemy!")

        # Apply damage to the enemy.
        # HINT: Look at the Enemy methods in game_utils.py.
        enemy.take_damage(dmg_amount)

    # Outcome 2 means the enemy won the RPS round.
    elif rps_outcome == 2:

        # Generate damage using the enemy's damage range.
        dmg_amount = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )

        print(f"You take {dmg_amount} damage!")

        # Apply damage to the player.
        player.take_damage(dmg_amount)


    # Outcome 3 is a draw, so no damage occurs.
    elif  rps_outcome == 3:
        pass


def rps(player: Player, enemy: Enemy) -> int:
    """
    Run one Rock-Paper-Scissors round.

    The function should:
    1. Ask the player to choose Rock, Paper, or Scissors.
    2. Validate the player's choice.
    3. Convert the player's valid choice to an integer.
    4. Generate the enemy's choice.
    5. Determine the winner using determine_rps_winner().
    6. Return the result of the round.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
    """

    # Ask the player to choose Rock, Paper, or Scissors.
    print(RPS_MESSAGE)
    player_rps_choice = input()

    # Validate the player's choice.
    while player_rps_choice not in VALID_RPS_CHOICES:
        print(RPS_REPEAT_MESSAGE)
        player_rps_choice = input()

    # The player's input is currently a string.
    # Convert it to an integer.
    player_rps_choice = int(player_rps_choice)

    # Ask the Enemy object to generate its RPS choice.
    # HINT: Look at the Enemy methods in game_utils.py.
    enemy_rps_choice = enemy.rps_choice()

    # Determine who won the round.
    rps_outcome = determine_rps_winner(
        player_rps_choice,
        enemy_rps_choice
    )

    return rps_outcome


def flee():
    """
    Display a message indicating that the player fled the battle
    and returned to town.
    """

    print("You fled the battle and returned to town.")


def defeat():
    """
    Handle the player losing the battle.

    The function should:
    1. Tell the player that their health reached zero.
    2. Display a game-over message.
    3. Pause until the player presses Enter.
    4. End the program.
    """

    print("Your health has reached zero!")
    print("Game over!")

    # Pause before ending the program.
    # Hint: use an input() without assignment
    input("Press enter to continue...")

    # End the program.
    sys.exit()


def victory(player: Player, enemy: Enemy):
    """
    Handle the player winning the battle.

    The function should:
    1. Display a message identifying the defeated enemy.
    2. Generate a random gold reward from 5 through 10.
    3. Display the amount of gold earned.
    4. Add the gold reward to the player's money.

    Args:
        player: The Player object representing the current player.
        enemy: The defeated Enemy object.
    """

    print()

    # Display the defeated enemy's name.
    print(f"You defeated {enemy.name}!")

    # Generate a random reward from 5 through 10 gold.
    gold = random.randint(5,10)

    print(f"You earned {gold} gold!")

    # Add the reward to the player's money.
    player.money += gold
    # Track victory and check achievements.
    record_victory(player)


#######################################################
# MAIN FUNCTION
#######################################################

def use_potion(player: Player, enemy: Enemy) -> bool:
    """Use one owned potion during battle.

    Returns True when a potion was successfully used.
    """
    print("\nPotions:")
    print(f'1. Healing Potion x{player.healing_potions}')
    print(f'2. Poison Potion x{player.poison_potions}')
    print("3. Cancel")

    choice = input()

    while choice not in ("1", "2", "3"):
        print("Please enter 1, 2, or 3.")
        choice = input()

    if choice == "1":
        if player.healing_potions <= 0:
            print("You do not have a Healing Potion.")
            return False

        if player.health >= player.max_health:
            print("Your health is already full.")
            return False

        old_health = player.health
        player.healing_potions -= 1
        player.heal(HEALING_POTION_HEAL)
        print(f"You used a Healing Potion and restored {player.health - old_health} health.")
        print(f"Your health is now {player.health}/{player.max_health}.")
        return True

    if choice == "2":
        if player.poison_potions <= 0:
            print("You do not have a Poison Potion.")
            return False

        player.poison_potions -= 1
        print(
            f"You used a Poison Potion. {enemy.name} is poisoned for "
            f"{POISON_POTION_ROUNDS} rounds and will take "
            f"{POISON_POTION_DAMAGE} damage per round."
        )
        # The caller adds the poison effect to the active battle.
        return True

    return False


def purple(text: str) -> str:
    """Return text wrapped in purple ANSI color codes."""
    return f"\033[95m{text}\033[0m"


def get_weapon_name(weapon_key: str) -> str:
    """Return a display name for a weapon key."""
    names = {
        "none": "None (fists)",
        "iron_blade": "Iron Blade",
        "war_hammer": "War Hammer",
        "shadow_dagger": "Shadow Dagger",
    }
    return names.get(weapon_key, "Unknown")


def show_enemy_status(enemy: Enemy, poison_rounds: int, bleed_rounds: int):
    """Display the enemy's current health and active effects."""
    print(f"\n--- Enemy Status ---")
    print(f"Name:   {enemy.name}")
    print(f"Health: {enemy.health}")
    effects = []
    if poison_rounds > 0:
        effects.append(f"Poisoned ({poison_rounds} round(s) left)")
    if bleed_rounds > 0:
        effects.append(f"Bleeding ({bleed_rounds} round(s) left)")
    if effects:
        print("Effects: " + ", ".join(effects))
    else:
        print("Effects: None")
    print("--------------------")


def view_and_equip(player: Player):
    """Show owned weapons and let the player equip one."""
    print("\n--- Your Weapons ---")

    if player.has_iron_blade:
        marker = " (equipped)" if player.equipped_weapon == "iron_blade" else ""
        print(f"1. {purple('Iron Blade')}{marker} - Slashing, causes Bleed")
    else:
        print("1. Iron Blade (not owned)")

    if player.has_war_hammer:
        marker = " (equipped)" if player.equipped_weapon == "war_hammer" else ""
        print(f"2. War Hammer{marker} - Blunt, hits harder")
    else:
        print("2. War Hammer (not owned)")

    if player.has_shadow_dagger:
        marker = " (equipped)" if player.equipped_weapon == "shadow_dagger" else ""
        print(f"3. {purple('Shadow Dagger')}{marker} - Special, higher min damage")
    else:
        print("3. Shadow Dagger (not owned)")

    print("4. Unequip (fight with fists)")
    print("5. Cancel")
    print(f"\nCurrently equipped: {get_weapon_name(player.equipped_weapon)}")

    choice = input("\nChoose a weapon to equip (or 5 to cancel): ")
    while choice not in ("1", "2", "3", "4", "5"):
        print("Please enter 1-5.")
        choice = input()

    if choice == "1":
        if player.has_iron_blade:
            player.equipped_weapon = "iron_blade"
            print(purple("You equipped the Iron Blade!"))
        else:
            print("You do not own an Iron Blade.")
    elif choice == "2":
        if player.has_war_hammer:
            player.equipped_weapon = "war_hammer"
            print("You equipped the War Hammer!")
        else:
            print("You do not own a War Hammer.")
    elif choice == "3":
        if player.has_shadow_dagger:
            player.equipped_weapon = "shadow_dagger"
            print(purple("You equipped the Shadow Dagger!"))
        else:
            print("You do not own a Shadow Dagger.")
    elif choice == "4":
        player.equipped_weapon = "none"
        print("You unequipped your weapon.")
    else:
        print("Cancelled.")


def calculate_player_damage(player: Player) -> int:
    """Calculate damage based on equipped weapon."""
    min_dmg = player.min_damage
    max_dmg = player.max_damage

    if player.equipped_weapon == "war_hammer":
        max_dmg += 3
    elif player.equipped_weapon == "shadow_dagger":
        min_dmg += 2

    return random.randint(min_dmg, max_dmg)


def battle(player: Player):
    """Run one complete battle encounter with potion support and weapons."""
    enemy = Enemy(
        name="Clarg'ar",
        health=6,
        min_damage=1,
        max_damage=3
    )

    fight_run_choice = fight_or_run(player, enemy)

    if fight_run_choice == "2":
        flee()
        input("Press Enter to continue...")
        return

    music.play_fight()

    fights_over = False
    winner = ""
    poison_rounds_remaining = 0
    bleed_rounds_remaining = 0

    while not fights_over:
        print("\nWhat will you do?")
        print("1. Fight")
        print("2. Use a potion")
        print("3. View Inventory / Equip Weapon")
        print("4. Check Enemy Status")
        print("5. Run")
        action = input()

        while action not in ("1", "2", "3", "4", "5"):
            print("Please enter 1, 2, 3, 4, or 5.")
            action = input()

        if action == "5":
            flee()
            return

        if action == "4":
            show_enemy_status(enemy, poison_rounds_remaining, bleed_rounds_remaining)
            continue

        if action == "3":
            view_and_equip(player)
            continue

        round_completed = False

        if action == "1":
            rps_outcome = rps(player, enemy)

            if rps_outcome == 1:
                dmg_amount = calculate_player_damage(player)
                print(f"You deal {dmg_amount} damage to the enemy!")
                enemy.take_damage(dmg_amount)

                if player.equipped_weapon == "iron_blade":
                    bleed_rounds_remaining = BLEED_ROUNDS
                    print(purple(
                        f"Iron Blade cuts deep! {enemy.name} is Bleeding "
                        f"for {BLEED_ROUNDS} rounds!"
                    ))

            elif rps_outcome == 2:
                dmg_amount = random.randint(enemy.min_damage, enemy.max_damage)
                print(f"You take {dmg_amount} damage!")
                player.take_damage(dmg_amount)

            round_completed = True

        elif action == "2":
            print("\nPotions:")
            print(f"1. Healing Potion x{player.healing_potions}")
            print(f"2. Poison Potion x{player.poison_potions}")
            print("3. Cancel")
            potion_choice = input()

            while potion_choice not in ("1", "2", "3"):
                print("Please enter 1, 2, or 3.")
                potion_choice = input()

            if potion_choice == "3":
                continue

            if potion_choice == "1":
                if player.healing_potions <= 0:
                    print("You do not have a Healing Potion.")
                    continue
                if player.health >= player.max_health:
                    print("Your health is already full.")
                    continue

                old_health = player.health
                player.healing_potions -= 1
                player.heal(HEALING_POTION_HEAL)
                restored = player.health - old_health
                print(f"You used a Healing Potion and restored {restored} health.")
                print(f"Your health is now {player.health}/{player.max_health}.")
                round_completed = True

            elif potion_choice == "2":
                if player.poison_potions <= 0:
                    print("You do not have a Poison Potion.")
                    continue

                player.poison_potions -= 1
                poison_rounds_remaining = POISON_POTION_ROUNDS
                print(
                    f"You used a Poison Potion. {enemy.name} is poisoned for "
                    f"{POISON_POTION_ROUNDS} rounds."
                )
                round_completed = True

        # Apply DoT effects after a completed round
        if round_completed and enemy.health > 0:
            if poison_rounds_remaining > 0:
                enemy.take_damage(POISON_POTION_DAMAGE)
                poison_rounds_remaining -= 1
                print(
                    f"Poison deals {POISON_POTION_DAMAGE} damage to {enemy.name}! "
                    f"{poison_rounds_remaining} poison round(s) remaining."
                )

            if bleed_rounds_remaining > 0:
                enemy.take_damage(BLEED_DAMAGE)
                bleed_rounds_remaining -= 1
                print(purple(
                    f"Bleed deals {BLEED_DAMAGE} damage to {enemy.name}! "
                    f"{bleed_rounds_remaining} bleed round(s) remaining."
                ))

        fights_over, winner = check_if_win_or_dead(player, enemy)

        if not fights_over:
            input("Press Enter to continue...")

    if winner == "enemy":
        defeat()
    elif winner == "player":
        victory(player, enemy)

    input("Press Enter to continue...")


def boss_battle(player: Player):
    """Run the next boss fight in the three-boss progression.

    Bosses have higher health and damage than regular enemies.
    All bosses enrage at 50% HP (permanent damage boost).
    The final boss (Nissan) also recovers health on enrage and
    can strike twice while enraged.
    """
    boss_number = player.bosses_defeated

    if boss_number >= 3:
        print("All bosses have been defeated")
        input("Press Enter to continue...")
        return

    # Gate each boss behind a minimum max_health requirement
    required_health = BOSS_HEALTH_REQUIREMENTS[boss_number]
    if player.max_health < required_health:
        print(
            f"\nYou are not strong enough to face this boss yet.\n"
            f"You need at least {required_health} max health "
            f"(you have {player.max_health}).\n"
            f"Buy Paper Armor or Vitality Tonics at the store to grow stronger."
        )
        input("Press Enter to continue...")
        return

    # Harder boss stats: (name, health, min_damage, max_damage)
    boss_data = [
        ("Nightbringer", 32, 3, 6),
        ("Black Rose", 42, 6, 10),
        ("Spirit Crusher", 75, 7, 12),
    ]
    name, health, min_damage, max_damage = boss_data[boss_number]

    enemy = Enemy(
        name=name,
        health=health,
        min_damage=min_damage,
        max_damage=max_damage,
    )
    boss_max_health = health
    enraged = False

    print(f"\nBoss fight: {enemy.name} approaches!")
    fight_run_choice = fight_or_run(player, enemy)

    if fight_run_choice == "2":
        flee()
        input("Press Enter to continue...")
        return

    music.play_boss()

    fights_over = False
    winner = ""
    poison_rounds_remaining = 0
    bleed_rounds_remaining = 0

    while not fights_over:
        print("\nWhat will you do?")
        print("1. Fight")
        print("2. Use a potion")
        print("3. View Inventory / Equip Weapon")
        print("4. Check Enemy Status")
        print("5. Run")
        action = input()

        while action not in ("1", "2", "3", "4", "5"):
            print("Please enter 1, 2, 3, 4, or 5.")
            action = input()

        if action == "5":
            flee()
            return

        if action == "4":
            show_enemy_status(enemy, poison_rounds_remaining, bleed_rounds_remaining)
            continue

        if action == "3":
            view_and_equip(player)
            continue

        round_completed = False

        if action == "1":
            rps_outcome = rps(player, enemy)

            if rps_outcome == 1:
                dmg_amount = calculate_player_damage(player)
                print(f"You deal {dmg_amount} damage to the enemy!")
                enemy.take_damage(dmg_amount)

                if player.equipped_weapon == "iron_blade":
                    bleed_rounds_remaining = BLEED_ROUNDS
                    print(purple(
                        f"Iron Blade cuts deep! {enemy.name} is Bleeding "
                        f"for {BLEED_ROUNDS} rounds!"
                    ))

            elif rps_outcome == 2:
                dmg_amount = random.randint(enemy.min_damage, enemy.max_damage)
                print(f"You take {dmg_amount} damage!")
                player.take_damage(dmg_amount)

                # Final boss unique mechanic: while enraged, a successful
                # hit is followed by a second fury strike.
                if (
                    boss_number == 2
                    and enraged
                    and player.health > 0
                    and enemy.health > 0
                ):
                    extra_dmg = random.randint(enemy.min_damage, enemy.max_damage)
                    print(
                        f"{enemy.name} strikes again in fury for "
                        f"{extra_dmg} damage!"
                    )
                    player.take_damage(extra_dmg)

            round_completed = True

        elif action == "2":
            print("\nPotions:")
            print(f"1. Healing Potion x{player.healing_potions}")
            print(f"2. Poison Potion x{player.poison_potions}")
            print("3. Cancel")
            potion_choice = input()

            while potion_choice not in ("1", "2", "3"):
                print("Please enter 1, 2, or 3.")
                potion_choice = input()

            if potion_choice == "3":
                continue

            if potion_choice == "1":
                if player.healing_potions <= 0:
                    print("You do not have a Healing Potion.")
                    continue
                if player.health >= player.max_health:
                    print("Your health is already full.")
                    continue

                old_health = player.health
                player.healing_potions -= 1
                player.heal(HEALING_POTION_HEAL)
                restored = player.health - old_health
                print(f"You used a Healing Potion and restored {restored} health.")
                print(f"Your health is now {player.health}/{player.max_health}.")
                round_completed = True

            elif potion_choice == "2":
                if player.poison_potions <= 0:
                    print("You do not have a Poison Potion.")
                    continue

                player.poison_potions -= 1
                poison_rounds_remaining = POISON_POTION_ROUNDS
                print(
                    f"You used a Poison Potion. {enemy.name} is poisoned for "
                    f"{POISON_POTION_ROUNDS} rounds."
                )
                round_completed = True

        if round_completed and enemy.health > 0:
            if poison_rounds_remaining > 0:
                enemy.take_damage(POISON_POTION_DAMAGE)
                poison_rounds_remaining -= 1
                print(
                    f"Poison deals {POISON_POTION_DAMAGE} damage to {enemy.name}! "
                    f"{poison_rounds_remaining} poison round(s) remaining."
                )

            if bleed_rounds_remaining > 0:
                enemy.take_damage(BLEED_DAMAGE)
                bleed_rounds_remaining -= 1
                print(purple(
                    f"Bleed deals {BLEED_DAMAGE} damage to {enemy.name}! "
                    f"{bleed_rounds_remaining} bleed round(s) remaining."
                ))

        # Enrage check: triggers the first time the boss falls to 50% HP.
        if (
            not enraged
            and enemy.health > 0
            and enemy.health <= boss_max_health // 2
        ):
            enraged = True
            if boss_number == 2:
                # Final boss: larger damage boost + one-time recovery.
                enemy.min_damage += 4
                enemy.max_damage += 6
                heal_amount = 20
                enemy.health = min(boss_max_health, enemy.health + heal_amount)
                print(f"\n{enemy.name} ROARS in fury!")
                print(
                    f"{enemy.name} recovers {heal_amount} health "
                    f"and becomes enraged!"
                )
                print(f"{enemy.name}'s attacks grow devastating!")
            else:
                enemy.min_damage += 3
                enemy.max_damage += 4
                print(f"\n{enemy.name} becomes enraged!")
                print(f"{enemy.name}'s attacks grow stronger!")

        fights_over, winner = check_if_win_or_dead(player, enemy)

        if not fights_over:
            input("Press Enter to continue...")

    if winner == "enemy":
        defeat()
        return

    print()
    print(f"You defeated {enemy.name}!")

    if boss_number < 2:
        reward = random.randint(
            BOSS_REGULAR_REWARD_LOW,
            BOSS_REGULAR_REWARD_HIGH,
        )
    else:
        reward = random.randint(
            FINAL_BOSS_REWARD_LOW,
            FINAL_BOSS_REWARD_HIGH,
        )

    player.money += reward
    player.bosses_defeated += 1

    # Track boss victory for achievements.
    record_victory(player)

    digit = random.randint(0, 9)
    player.boss_codes.append(digit)

    print(f"You earned {reward} gold!")
    print(f"As {enemy.name} falls, they whisper a number: {digit}")
    print("You sense this number is part of a greater secret...")

    input("Press Enter to continue...")
