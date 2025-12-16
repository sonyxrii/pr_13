from abc import ABC, abstractmethod

class AttackStrategy(ABC):
    #Abstract Strategy: Defines the attack algorithm interface
    @abstractmethod
    def execute_attack(self, attacker: 'Character', target: 'Character', base_damage: int) -> str:
        pass

class NormalAttack(AttackStrategy):
    #Concrete Strategy: Default physical attack.
    def execute_attack(self, attacker: 'Character', target: 'Character', base_damage: int) -> str:
        # Standard damage calculation logic from PR2
        damage = base_damage - target.armor
        if damage < 0: damage = 0
        target.take_damage(damage)
        return f"{attacker.name} performs a Normal Attack for {damage} damage!"

class FireAttack(AttackStrategy):
    #Concrete Strategy: Fire attack (deals extra damage).
    def execute_attack(self, attacker: 'Character', target: 'Character', base_damage: int) -> str:
        # Example logic: 5 extra damage
        damage = base_damage + 5 - target.armor 
        if damage < 0: damage = 0
        target.take_damage(damage)
        return f"{attacker.name} unleashes a Fire Attack for {damage} damage!"

class Item:
    # Base class for items.
    def __init__(self, name: str, strategy: AttackStrategy = NormalAttack()):
        self.name = name
        self.attack_strategy = strategy
    
    def to_dict(self):
        # Base implementation
        return {"class": self.__class__.__name__, "name": self.name}
    
    @classmethod
    def from_dict(cls, data: dict):
        # Base implementation
        return cls(data["name"])

class Weapon(Item):
    def __init__(self, name: str, attack_bonus: int, strategy: AttackStrategy = NormalAttack()):
        super().__init__(name, strategy) # Pass strategy up to Item
        self.attack_bonus = attack_bonus
        
    def to_dict(self) -> dict:
        # Override to add specific fields
        data = super().to_dict()
        data["attack_bonus"] = self.attack_bonus
        return data

    @classmethod
    def from_dict(cls, data: dict):
        # Override to rebuild specific class
        return cls(data["name"], data["attack_bonus"])

class Armor(Item):
    def __init__(self, name: str, armor_bonus: int):
        super().__init__(name)
        self.armor_bonus = armor_bonus

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["armor_bonus"] = self.armor_bonus
        return data

    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["name"], data["armor_bonus"])