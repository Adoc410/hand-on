"""Entity base class for all combat-capable beings in the game."""

from typing import Dict, Literal
from abc import ABC, abstractmethod

StatType = Literal["STR", "DEX", "CON", "INT", "WIS", "CHA"]


class Entity(ABC):
    """Abstract base class for all entities that can participate in combat."""
    
    def __init__(
        self,
        name: str,
        hp: int,
        armor_class: int = 10,
        level: int = 1
    ) -> None:
        """Initialize a new entity."""
        self.name: str = name
        self.stats: Dict[StatType, int] = {
            "STR": 10,
            "DEX": 10,
            "CON": 10,
            "INT": 10,
            "WIS": 10,
            "CHA": 10
        }
        self.hp: int = hp
        self.max_hp: int = hp
        self.armor_class: int = armor_class
        self.level: int = level

    def get_modifier(self, stat: StatType) -> int:
        """Calculate the ability modifier for a given stat."""
        return (self.stats[stat] - 10) // 2

    def is_alive(self) -> bool:
        """Check if the entity is still alive."""
        return self.hp > 0

    def take_damage(self, damage: int) -> None:
        """Apply damage to the entity."""
        self.hp = max(0, self.hp - damage)
        if self.hp == 0:
            print(f"{self.name} has fallen!")

    def heal(self, amount: int) -> None:
        """Heal the entity."""
        old_hp: int = self.hp
        self.hp = min(self.max_hp, self.hp + amount)
        actual_heal: int = self.hp - old_hp
        print(f"{self.name} healed for {actual_heal} HP!")

    @abstractmethod
    def get_attack_modifier(self) -> int:
        """Get the modifier used for attack rolls."""
        pass

    def __str__(self) -> str:
        """Return a string representation of the entity."""
        return f"{self.name} (HP: {self.hp}/{self.max_hp})"
