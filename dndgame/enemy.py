"""Enemy module for D&D adventure game."""

from typing import Dict
from dndgame.entity import Entity, StatType


class Enemy(Entity):
    """Represents an enemy creature in the D&D game."""
    
    def __init__(
        self,
        name: str,
        enemy_type: str,
        hp: int,
        armor_class: int = 10,
        level: int = 1,
        damage_die: int = 4
    ) -> None:
        """Initialize a new enemy."""
        super().__init__(name, hp, armor_class, level)
        self.enemy_type: str = enemy_type
        self.damage_die: int = damage_die

    def set_stats(self, stats: Dict[StatType, int]) -> None:
        """Set the enemy's ability scores."""
        self.stats.update(stats)

    def get_attack_modifier(self) -> int:
        """Get the modifier used for attack rolls."""
        return self.get_modifier("STR")

    def __str__(self) -> str:
        """Return a string representation of the enemy."""
        return f"{self.enemy_type} - {self.name} (HP: {self.hp}/{self.max_hp})"


def create_goblin(name: str = "Goblin") -> Enemy:
    """Factory function to create a standard goblin enemy."""
    goblin = Enemy(name, "Goblin", hp=7, armor_class=13, level=1, damage_die=4)
    goblin.set_stats({
        "STR": 8,
        "DEX": 14,
        "CON": 10,
        "INT": 10,
        "WIS": 8,
        "CHA": 8
    })
    return goblin


def create_orc(name: str = "Orc") -> Enemy:
    """Factory function to create a standard orc enemy."""
    orc = Enemy(name, "Orc", hp=15, armor_class=13, level=2, damage_die=8)
    orc.set_stats({
        "STR": 16,
        "DEX": 12,
        "CON": 16,
        "INT": 7,
        "WIS": 11,
        "CHA": 10
    })
    return orc
