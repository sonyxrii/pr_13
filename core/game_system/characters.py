
from .items import Weapon, Armor
from abc import ABC, abstractmethod
import copy

class CharacterState(ABC):
    #Abstract State class for Character's defense mode.
    @abstractmethod
    def handle_defense(self, character: 'Character') -> str:
      pass

class NormalState(CharacterState):
    #Default state: No special defense bonus.
    def handle_defense(self, character) -> str:
        return f"{character.name} is in Normal State."

class DefendingState(CharacterState):
    #State when the character is actively defending 
    def handle_defense(self, character) -> str:
        # temporarily double armor for the duration of the defense
        return f"{character.name} is actively defending, armor doubled!"
        

class CharacterMemento:
    #Stores the internal state of the Character 
    def __init__(self, name, health, armor, attack_power, description):
        self._name = name
        self._health = health
        self._armor = armor
        self._attack_power = attack_power
        self._description = description

    def get_state(self) -> dict:
        #Returns the full state dictionary
        return {
            "name": self._name,
            "health": self._health,
            "armor": self._armor,
            "attack_power": self._attack_power,
            "description": self._description
        }

class Character:
    def __init__(self, name: str, health: int, armor: int, attack_power: int, description: str = "A mysterious entity."):
        self.name = name
        self.__health = health
        self.__max_health = health
        self.__armor = armor
        self.__attack_power = attack_power
        self.__inventory = []
        self.description = description 
        self.state: CharacterState = NormalState() 


    @property
    def health(self) -> int: return self.__health
    @property
    def armor(self) -> int: return self.__armor
    @property
    def attack_power(self) -> int: return self.__attack_power
    @property
    def is_alive(self) -> bool: return self.__health > 0

    def set_state(self, state: CharacterState) -> str:
        # Changes the character's internal state.

        self.state = state
        return self.state.handle_defense(self)

    def save(self) -> CharacterMemento:
        # Saves the current internal state to a Memento object.

        return CharacterMemento(
            self.name,
            self.__health,
            self.__armor,
            self.__attack_power,
            self.description
        )

    def restore(self, memento: CharacterMemento):
        # Restores the character's state from a Memento object.

        state = memento.get_state()
        self.__health = state["health"]
        self.__armor = state["armor"]
        self.__attack_power = state["attack_power"]
        self.description = state["description"]
        self.name = state["name"]

    def equip(self, item) -> str:
        self.__inventory.append(item)
        if isinstance(item, Weapon):
            self.__attack_power += item.attack_bonus
            return f"{self.name} equips {item.name}. ATK is now {self.__attack_power}."
        if isinstance(item, Armor):
            self.__armor += item.armor_bonus
            return f"{self.name} equips {item.name}. Armor is now {self.__armor}."
        return f"{self.name} equips {item.name}."

    def attack(self, target: 'Character') -> (int, str):
        # The damage calculation here can be modified by the Strategy Pattern 

        damage = self.__attack_power - target.armor
        if damage < 0: damage = 0
        target.take_damage(damage)
        message = f"{self.name} attacks {target.name} for {damage} damage!"
        return damage, message

    def heal(self, amount: int) -> str:
        self.__health += amount
        if self.__health > self.__max_health: self.__health = self.__max_health
        return f"{self.name} heals for {amount} HP. Current HP: {self.__health}."

    def take_damage(self, amount: int):
        self.__health -= amount

    def use_ability(self, target: 'Character') -> (int, str):
        return 0, f"{self.name} has no special ability."
    

    def to_dict(self) -> dict:
        # Converts the object state for correct JSON serialization.
        return {
            "class": self.__class__.__name__,
            "name": self.name,
            "health": self.__health,
            "armor": self.__armor,
            "attack_power": self.__attack_power,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data: dict):
        #Creates an object from a deserialized dictionary.
        return cls(
            data["name"],
            data["health"],
            data["armor"],
            data["attack_power"],
            data.get("description", "Loaded entity.")
        )
    

class Warrior(Character):
    def use_ability(self, target: 'Character') -> (int, str):
        damage = int(self.attack_power * 1.5) - target.armor
        if damage < 0: damage = 0
        target.take_damage(damage)
        message = f"{self.name} uses 'Power Strike' on {target.name} for {damage} damage!"
        return damage, message

class Hunter(Character):
    def use_ability(self, target: 'Character') -> (int, str):
        damage = 20
        target.take_damage(damage)
        message = f"{self.name} uses 'Piercing Shot' at {target.name} for {damage} armor-piercing damage!"
        return damage, message