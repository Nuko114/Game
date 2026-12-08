import json
import os
import random

# Save file lives next to the game scripts
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "savegame.json")


class Player:
    def __init__(
            self, 
            name:str, 
            max_health:int, 
            money:int,
            min_damage:int,
            max_damage:int):
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.min_damage = min_damage
        self.max_damage = max_damage
        self.money = money
        self.has_weighted_rock = False
        self.has_paper_armor = False
        self.has_sharpened_scissors = False
        self.has_crown = False
        self.healing_potions = 0
        self.poison_potions = 0
        self.bosses_defeated = 0
        self.boss_codes = []  # digits received from defeated bosses (in order)
        self.vault_unlocked = False

         # Achievement system
        self.battles_won = 0
        self.achievements = []

        # New weapons
        self.has_iron_blade = False
        self.has_war_hammer = False
        self.has_shadow_dagger = False
        self.equipped_weapon = "none"  # "none", "iron_blade", "war_hammer", "shadow_dagger"

    def take_damage(self, dmg:int):
        self.health -= dmg

    def refill_health(self):
        self.health = self.max_health

    def heal(self, amount: int):
        self.health = min(self.max_health, self.health + amount)

    def pay_gold(self, price:int):
        self.money -= price

    def update_min_dmg(self, bonus:int):
        self.min_damage += bonus

    def update_max_dmg(self, bonus:int):
        self.max_damage += bonus

    def update_max_health(self, bonus:int):
        self.max_health += bonus

    def to_dict(self) -> dict:
        """Serialize the player to a plain dictionary for saving."""
        return {
            "name": self.name,
            "max_health": self.max_health,
            "health": self.health,
            "money": self.money,
            "min_damage": self.min_damage,
            "max_damage": self.max_damage,
            "has_weighted_rock": self.has_weighted_rock,
            "has_paper_armor": self.has_paper_armor,
            "has_sharpened_scissors": self.has_sharpened_scissors,
            "has_crown": self.has_crown,
            "healing_potions": self.healing_potions,
            "poison_potions": self.poison_potions,
            "bosses_defeated": self.bosses_defeated,
            "boss_codes": list(self.boss_codes),
            "vault_unlocked": self.vault_unlocked,
            "battles_won": self.battles_won,
            "achievements": self.achievements,
            "has_iron_blade": self.has_iron_blade,
            "has_war_hammer": self.has_war_hammer,
            "has_shadow_dagger": self.has_shadow_dagger,
            "equipped_weapon": self.equipped_weapon,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Player":
        """Create a Player from a saved dictionary."""
        player = cls(
            name=data["name"],
            max_health=data["max_health"],
            money=data["money"],
            min_damage=data["min_damage"],
            max_damage=data["max_damage"],
        )
        player.health = data["health"]
        player.has_weighted_rock = data.get("has_weighted_rock", False)
        player.has_paper_armor = data.get("has_paper_armor", False)
        player.has_sharpened_scissors = data.get("has_sharpened_scissors", False)
        player.has_crown = data.get("has_crown", False)
        player.healing_potions = data.get("healing_potions", 0)
        player.poison_potions = data.get("poison_potions", 0)
        player.bosses_defeated = data.get("bosses_defeated", 0)
        player.boss_codes = list(data.get("boss_codes", []))
        player.vault_unlocked = data.get("vault_unlocked", False)
        player.battles_won = data.get("battles_won", 0)
        player.achievements = data.get("achievements", [])
        player.has_iron_blade = data.get("has_iron_blade", False)
        player.has_war_hammer = data.get("has_war_hammer", False)
        player.has_shadow_dagger = data.get("has_shadow_dagger", False)
        player.equipped_weapon = data.get("equipped_weapon", "none")
        return player


def save_game(player: Player) -> bool:
    """Write the player's state to the save file. Returns True on success."""
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(player.to_dict(), f, indent=2)
        return True
    except OSError:
        return False


def load_game() -> Player | None:
    """Load a player from the save file. Returns None if no valid save exists."""
    if not os.path.isfile(SAVE_FILE):
        return None
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return Player.from_dict(data)
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        return None


def save_exists() -> bool:
    """Return True if a save file is present on disk."""
    return os.path.isfile(SAVE_FILE)


class Enemy:
    def __init__(
            self, 
            name:str, 
            health:int,
            min_damage:int,
            max_damage:int):
        self.name = name
        self.health = health
        self.min_damage = min_damage
        self.max_damage = max_damage

    def rps_choice(self):
        return random.randint(1,3)
    
    def take_damage(self, dmg:int):
        self.health -= dmg
