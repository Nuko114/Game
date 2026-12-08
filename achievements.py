
# Achievement and Reward System
# Endreas Spriggs

ACHIEVEMENTS = {
    "First Blood": {
        "description": "Win your first battle",
        "reward": 25
    },
    "Warrior": {
        "description": "Win 5 battles",
        "reward": 100
    },
    "Survivor": {
        "description": "Win a battle with 10 health or less",
        "reward": 75
    },
    "Legend of the Three Hands": {
        "description": "Win 10 battles",
        "reward": 250
    }
}


def unlock_achievement(player, name):
    # Prevent duplicate achievement rewards
    if name not in player.achievements:
        player.achievements.append(name)

        reward = ACHIEVEMENTS[name]["reward"]
        player.money += reward

        print("\n================================")
        print("     ACHIEVEMENT UNLOCKED!")
        print(f"     {name}")
        print(f"     Bonus Gold: {reward}")
        print("================================")


def record_victory(player):
    # Track the player's battle victories
    player.battles_won += 1

    if player.battles_won >= 1:
        unlock_achievement(player, "First Blood")

    if player.battles_won >= 5:
        unlock_achievement(player, "Warrior")

    if 0 < player.health <= 10:
        unlock_achievement(player, "Survivor")

    if player.battles_won >= 10:
        unlock_achievement(player, "Legend of the Three Hands")


def display_achievements(player):
    print("\n======= ACHIEVEMENT HALL =======")
    print(f"Battles Won: {player.battles_won}")
    print(f"Achievements: {len(player.achievements)}/{len(ACHIEVEMENTS)}")

    for name, details in ACHIEVEMENTS.items():
        if name in player.achievements:
            status = "UNLOCKED"
        else:
            status = "LOCKED"

        print(f"\n[{status}] {name}")
        print(details["description"])
        print(f"Reward: {details['reward']} gold")

    print("================================")
