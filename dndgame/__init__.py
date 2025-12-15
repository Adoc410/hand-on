"""D&D Adventure Game Package.

A text-based D&D-style adventure game with combat mechanics,
character creation, and enemy encounters.
"""

from dndgame.character import Character
from dndgame.entity import Entity
from dndgame.enemy import Enemy, create_goblin, create_orc
from dndgame.combat import Combat
from dndgame.dice import roll, roll_with_advantage, roll_with_disadvantage
from dndgame.spells import Spell, SpellBook

__all__ = [
    "Character",
    "Entity",
    "Enemy",
    "create_goblin",
    "create_orc",
    "Combat",
    "roll",
    "roll_with_advantage",
    "roll_with_disadvantage",
    "Spell",
    "SpellBook",
]

__version__ = "1.0.0"