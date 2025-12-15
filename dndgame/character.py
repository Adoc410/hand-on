"""Character module for D&D adventure game.

This module defines the Character class which represents a player character
with stats, racial bonuses, and combat attributes following D&D 5e rules.
"""

from typing import Dict, Literal
from dndgame.dice import roll
from dndgame.entity import Entity, StatType

# Type alias for valid races
RaceType = Literal["Dwarf", "Elf", "Human", "Halfling"]


class Character(Entity):
    """Represents a player character in the D&D game.
    
    A character has six core ability scores (Strength, Dexterity, Constitution,
    Intelligence, Wisdom, and Charisma), a race that provides bonuses, and
    combat statistics like HP and armor class.
    
    Attributes:
        name: The character's name.
        race: The character's race (Dwarf, Elf, Human, or Halfling).
        stats: Dictionary mapping stat names to their values (3-20 range).
        base_hp: Base hit points before Constitution modifier.
        hp: Current hit points.
        max_hp: Maximum hit points.
        level: Character level (starts at 1).
        armor_class: Armor class for combat (base 10).
        
    Example:
        >>> character = Character("Thorin", "Dwarf", 10)
        >>> character.roll_stats()
        >>> character.apply_racial_bonuses()
        >>> print(character.get_modifier("STR"))
        2
    """
    
    # Racial bonus configuration
    RACIAL_BONUSES: Dict[RaceType, Dict[str, int]] = {
        "Dwarf": {"CON": 2},
        "Elf": {"DEX": 2},
        "Human": {"STR": 1, "DEX": 1, "CON": 1, "INT": 1, "WIS": 1, "CHA": 1},
        "Halfling": {"DEX": 2}
    }
    
    def __init__(
        self,
        name: str,
        race: RaceType,
        base_hp: int
    ) -> None:
        """Initialize a new character.
        
        Args:
            name: The character's name.
            race: The character's race (must be Dwarf, Elf, Human, or Halfling).
            base_hp: Base hit points before Constitution modifier is applied.
            
        Raises:
            ValueError: If race is not a valid race type.
        """
        if race not in Character.RACIAL_BONUSES:
            raise ValueError(
                f"Invalid race: {race}. "
                f"Must be one of {list(Character.RACIAL_BONUSES.keys())}"
            )
        
        super().__init__(name, hp=base_hp, armor_class=10, level=1)
        self.race: RaceType = race
        self.base_hp: int = base_hp

    def roll_stats(self) -> None:
        """Roll ability scores for all six D&D stats.
        
        Rolls 3d6 for each of the six ability scores: STR, DEX, CON, INT, WIS, CHA.
        After rolling stats, calculates the character's maximum HP based on
        base HP plus Constitution modifier, and sets current HP equal to max HP.
        
        The roll results are printed to console during the process.
        """
        print("Rolling stats...\n")
        stats: list[StatType] = ["STR", "DEX", "CON", "INT", "WIS", "CHA"]
        
        for stat in stats:
            print(f"Rolling {stat}...")
            self.stats[stat] = roll(6, 3)

        self.max_hp = self.base_hp + self.get_modifier("CON")
        self.hp = self.max_hp

    def apply_racial_bonuses(self) -> None:
        """Apply racial bonuses to character stats based on race.
        
        Different races receive different stat bonuses following D&D 5e rules:
        - Dwarf: +2 Constitution
        - Elf: +2 Dexterity  
        - Human: +1 to all ability scores
        - Halfling: +2 Dexterity
        
        This method should be called after roll_stats() to apply the bonuses
        to the rolled values. The bonus configuration is stored in the
        RACIAL_BONUSES class attribute, making it easy to add new races.
        """
        bonuses = Character.RACIAL_BONUSES.get(self.race, {})
        for stat, bonus in bonuses.items():
            if stat in self.stats:
                self.stats[stat] += bonus  # type: ignore

    def get_attack_modifier(self) -> int:
        """Get the modifier used for attack rolls.
        
        Characters typically use Strength for melee weapon attacks.
        
        Returns:
            The Strength modifier for attack rolls.
        """
        return self.get_modifier("STR")

    def __str__(self) -> str:
        """Return a string representation of the character.
        
        Returns:
            A formatted string showing race, name, and HP.
        """
        return f"{self.race} - {self.name} (HP: {self.hp}/{self.max_hp})"