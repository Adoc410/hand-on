"""Spell system for D&D adventure game.

This module defines spells and spellbooks for casting magical abilities.
"""

from typing import List, Optional
from dndgame.entity import Entity


class Spell:
    """Represents a magical spell that can be cast.
    
    Attributes:
        name: The spell's name.
        level: Spell level (0-9 in D&D 5e).
        school: School of magic (e.g., Evocation, Abjuration).
        spell_power: The power/damage rating of the spell.
        
    Example:
        >>> fireball = Spell("Fireball", 3, "Evocation", 8)
        >>> print(fireball.name)
        'Fireball'
    """
    
    def __init__(
        self,
        name: str,
        level: int,
        school: str,
        spell_power: int
    ) -> None:
        """Initialize a new spell.
        
        Args:
            name: The spell's name.
            level: Spell level (0-9).
            school: School of magic.
            spell_power: The power/damage rating.
            
        Raises:
            ValueError: If level is not between 0 and 9.
        """
        if not 0 <= level <= 9:
            raise ValueError(f"Spell level must be 0-9, got {level}")
            
        self.name: str = name
        self.level: int = level
        self.school: str = school
        self.spell_power: int = spell_power

    def cast(self, caster: Optional[Entity], target: Optional[Entity]) -> None:
        """Cast the spell.
        
        Currently a placeholder for spell casting logic.
        
        Args:
            caster: The entity casting the spell.
            target: The target of the spell.
        """
        if caster and target:
            print(f"{caster.name} casts {self.name} on {target.name}!")
        else:
            print(f"{self.name} fizzles out...")

    def __str__(self) -> str:
        """Return a string representation of the spell.
        
        Returns:
            Formatted spell information.
        """
        return f"{self.name} (Level {self.level} {self.school})"


class SpellBook:
    """Collection of spells that a character knows.
    
    Attributes:
        spells: List of Spell objects.
        
    Example:
        >>> spellbook = SpellBook()
        >>> spellbook.add_spell(Spell("Magic Missile", 1, "Evocation", 3))
        >>> len(spellbook.spells)
        1
    """
    
    def __init__(self) -> None:
        """Initialize an empty spellbook."""
        self.spells: List[Spell] = []

    def add_spell(self, spell: Spell) -> None:
        """Add a spell to the spellbook.
        
        Args:
            spell: The spell to add.
        """
        self.spells.append(spell)

    def get_available_spells(self, spell_level: int) -> List[Spell]:
        """Get all spells that can be cast at or below a given level.
        
        Uses functional programming (list comprehension) to filter spells.
        
        Args:
            spell_level: Maximum spell level available.
            
        Returns:
            List of spells at or below the given level.
            
        Example:
            >>> spellbook = SpellBook()
            >>> spellbook.add_spell(Spell("Magic Missile", 1, "Evocation", 3))
            >>> spellbook.add_spell(Spell("Fireball", 3, "Evocation", 8))
            >>> available = spellbook.get_available_spells(2)
            >>> len(available)
            1
        """
        return [spell for spell in self.spells if spell.level <= spell_level]

    def get_spells_by_school(self, school: str) -> List[Spell]:
        """Get all spells from a specific school of magic.
        
        Uses functional programming (list comprehension) to filter spells.
        
        Args:
            school: The school of magic to filter by.
            
        Returns:
            List of spells from the given school.
        """
        return [spell for spell in self.spells if spell.school == school]

    def get_spell_names(self) -> List[str]:
        """Get names of all spells in the spellbook.
        
        Uses functional programming (list comprehension) to extract names.
        
        Returns:
            List of spell names.
        """
        return [spell.name for spell in self.spells]

    def has_spell(self, spell_name: str) -> bool:
        """Check if spellbook contains a spell with the given name.
        
        Uses functional programming (any with generator) to check.
        
        Args:
            spell_name: Name of the spell to check for.
            
        Returns:
            True if spell exists in spellbook, False otherwise.
        """
        return any(spell.name == spell_name for spell in self.spells)

    def __len__(self) -> int:
        """Return the number of spells in the spellbook.
        
        Returns:
            Number of spells.
        """
        return len(self.spells)

    def __str__(self) -> str:
        """Return a string representation of the spellbook.
        
        Returns:
            Formatted list of all spells.
        """
        if not self.spells:
            return "Empty Spellbook"
        return "\n".join(str(spell) for spell in self.spells)