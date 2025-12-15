"""Dice rolling utilities for D&D game mechanics.

This module provides functions for rolling dice with various mechanics
including standard rolls, advantage, and disadvantage.
"""

import random
from typing import List


def roll(dice_type: int, number_of_dice: int) -> int:
    """Roll one or more dice and return the sum.
    
    Simulates rolling physical dice by generating random numbers between
    1 and dice_type for each die, then summing the results.
    
    Args:
        dice_type: The type of die to roll (e.g., 6 for d6, 20 for d20).
        number_of_dice: How many dice to roll.
        
    Returns:
        The sum of all dice rolled.
        
    Example:
        >>> # Rolling 2d6 might return values from 2 to 12
        >>> result = roll(6, 2)
        >>> assert 2 <= result <= 12
    """
    rolls: List[int] = []
    total: int = 0
    
    for _ in range(number_of_dice):
        roll_result: int = random.randint(1, dice_type)
        rolls.append(roll_result)
        total += roll_result
        
    print(f"Rolling {number_of_dice}d{dice_type}: {rolls} = {total}")
    return total


def roll_with_advantage(dice_type: int) -> int:
    """Roll with advantage (roll twice, take highest).
    
    In D&D 5e, advantage means you roll the die twice and take the higher
    result. This is typically granted by favorable conditions in combat
    or skill checks.
    
    Args:
        dice_type: The type of die to roll (e.g., 20 for d20).
        
    Returns:
        The higher of the two rolls.
        
    Example:
        >>> # Rolling d20 with advantage
        >>> result = roll_with_advantage(20)
        >>> assert 1 <= result <= 20
    """
    roll1: int = roll(dice_type, 1)
    roll2: int = roll(dice_type, 1)
    return max(roll1, roll2)


def roll_with_disadvantage(dice_type: int) -> int:
    """Roll with disadvantage (roll twice, take lowest).
    
    In D&D 5e, disadvantage means you roll the die twice and take the lower
    result. This is typically caused by unfavorable conditions in combat
    or skill checks.
    
    Args:
        dice_type: The type of die to roll (e.g., 20 for d20).
        
    Returns:
        The lower of the two rolls.
        
    Example:
        >>> # Rolling d20 with disadvantage
        >>> result = roll_with_disadvantage(20)
        >>> assert 1 <= result <= 20
    """
    roll1: int = roll(dice_type, 1)
    roll2: int = roll(dice_type, 1)
    return min(roll1, roll2)