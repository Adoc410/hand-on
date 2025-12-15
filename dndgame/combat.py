"""Combat system for D&D adventure game.

This module implements the turn-based combat mechanics including
initiative, attack rolls, damage calculation, and combat flow.
"""

from typing import List
from dndgame.dice import roll
from dndgame.entity import Entity


class Combat:
    """Manages turn-based combat between entities.
    
    The Combat class handles initiative rolling, turn order, attack resolution,
    and tracks combat state until one side is defeated.
    
    Attributes:
        player: The player character entity.
        enemy: The enemy entity.
        round: Current combat round number.
        initiative_order: List of entities in turn order.
        
    Example:
        >>> from dndgame.character import Character
        >>> from dndgame.enemy import create_goblin
        >>> player = Character("Hero", "Human", 10)
        >>> goblin = create_goblin()
        >>> combat = Combat(player, goblin)
        >>> combat.start()
    """
    
    def __init__(self, player: Entity, enemy: Entity) -> None:
        """Initialize a new combat encounter.
        
        Args:
            player: The player character entity.
            enemy: The enemy entity to fight.
        """
        self.player: Entity = player
        self.enemy: Entity = enemy
        self.round: int = 0
        self.initiative_order: List[Entity] = []

    def roll_initiative(self) -> List[Entity]:
        """Roll initiative to determine combat order.
        
        Both the player and enemy roll d20 + Dexterity modifier.
        The entity with the higher roll goes first. If tied, player goes first.
        
        Returns:
            List of entities in turn order (highest initiative first).
        """
        player_init: int = roll(20, 1) + self.player.get_modifier("DEX")
        enemy_init: int = roll(20, 1) + self.enemy.get_modifier("DEX")

        print(f"\n{self.player.name} initiative: {player_init}")
        print(f"{self.enemy.name} initiative: {enemy_init}\n")

        if player_init >= enemy_init:
            self.initiative_order = [self.player, self.enemy]
            print(f"{self.player.name} goes first!\n")
        else:
            self.initiative_order = [self.enemy, self.player]
            print(f"{self.enemy.name} goes first!\n")

        return self.initiative_order

    def attack(self, attacker: Entity, defender: Entity) -> int:
        """Resolve an attack from one entity to another.
        
        Rolls d20 + attack modifier against the defender's armor class.
        If the attack hits, rolls for damage and applies it to the defender.
        
        Args:
            attacker: The entity making the attack.
            defender: The entity being attacked.
            
        Returns:
            The amount of damage dealt (0 if the attack misses).
        """
        attack_roll: int = roll(20, 1) + attacker.get_attack_modifier()
        
        print(f"{attacker.name} attacks {defender.name}!")
        print(f"Attack roll: {attack_roll} vs AC {defender.armor_class}")
        
        if attack_roll >= defender.armor_class:
            # Determine damage die based on entity type
            damage_die: int = 6  # Default weapon damage
            if hasattr(attacker, 'damage_die'):
                damage_die = attacker.damage_die  # type: ignore
                
            damage: int = roll(damage_die, 1) + attacker.get_attack_modifier()
            damage = max(1, damage)  # Minimum 1 damage
            
            print(f"Hit! {damage} damage dealt!")
            defender.take_damage(damage)
            return damage
        else:
            print("Miss!")
            return 0

    def combat_round(self) -> bool:
        """Execute one round of combat.
        
        Each entity in initiative order takes their turn to attack.
        The round ends when all entities have acted or if combat ends.
        
        Returns:
            True if combat should continue, False if combat has ended.
        """
        self.round += 1
        print(f"\n{'='*50}")
        print(f"Round {self.round}")
        print(f"{'='*50}")
        
        for entity in self.initiative_order:
            if not self.player.is_alive() or not self.enemy.is_alive():
                return False
                
            # Determine who to attack
            if entity == self.player:
                target = self.enemy
            else:
                target = self.player
                
            self.attack(entity, target)
            print(f"\n{self.player.name}: {self.player.hp}/{self.player.max_hp} HP")
            print(f"{self.enemy.name}: {self.enemy.hp}/{self.enemy.max_hp} HP\n")
            
            if not target.is_alive():
                return False
                
        return True

    def start(self) -> Entity:
        """Start and run the combat encounter.
        
        Rolls initiative and then executes combat rounds until one side
        is defeated (HP reaches 0).
        
        Returns:
            The winning entity.
            
        Example:
            >>> combat = Combat(player, enemy)
            >>> winner = combat.start()
            >>> print(f"{winner.name} is victorious!")
        """
        print(f"\n{'='*50}")
        print(f"COMBAT START: {self.player.name} vs {self.enemy.name}")
        print(f"{'='*50}\n")
        
        self.roll_initiative()
        
        while self.player.is_alive() and self.enemy.is_alive():
            continue_combat = self.combat_round()
            if not continue_combat:
                break
        
        # Determine winner
        if self.player.is_alive():
            print(f"\n{self.player.name} is victorious!")
            return self.player
        else:
            print(f"\n{self.enemy.name} is victorious!")
            print("You have been defeated!")
            return self.enemy