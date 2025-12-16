
from .i_command import ICommand
from infra.i_displayer import IDisplayer
from infra.repository import Repository
from core.game_system.characters import Warrior, Hunter, Character, CharacterState, NormalState, DefendingState
from core.game_system.items import AttackStrategy, NormalAttack, FireAttack, Weapon
from core.presentation_service import PresentationService
from core.game_system.characters import CharacterMemento 


class GameCaretaker:
    def __init__(self):
        self.mementos = {}

    def save_snapshot(self, char: Character, slot: str):
        #Creates and stores a Memento for a character
        self.mementos[slot] = char.save()
        
    def restore_snapshot(self, char: Character, slot: str):
        #Restores a character's state from a stored Memento
        if slot in self.mementos:
            char.restore(self.mementos[slot])
            return True
        return False

class GameContext:
    def __init__(self, repo: Repository, displayer: IDisplayer):
        self.repository = repo 
        self.displayer = displayer
        self.caretaker = GameCaretaker()

class CardCommand(ICommand):
    def __init__(self, context: GameContext):
        self._context = context

    @property
    def name(self) -> str: return "card"
    @property
    def description(self) -> str: return "card <char_key> - Displays a detailed character card."

    def execute(self, args: list):
        if not args:
            self._context.displayer.display("Usage: card <char_key>")
            return

        char_key = args[0].lower()
        if char_key not in self._context.repository.characters: 
            self._context.displayer.display(f"Error: Character '{char_key}' not found.")
            return

        char = self._context.repository.characters[char_key]
        card_output = PresentationService.render_character_card(char)

        self._context.displayer.display("-" * 30)
        self._context.displayer.display(card_output)
        self._context.displayer.display("-" * 30)

class LsCommand(ICommand):
    def __init__(self, context: GameContext):
        self._context = context
    
    @property
    def name(self) -> str: return "ls"
    @property
    def description(self) -> str: return "ls <char|item> - Lists all objects."

    def execute(self, args: list):
        if not args:
            self._context.displayer.display("Usage: ls <char|item>")
            return
        
        category = args[0].lower()
        if category == "char":
            self._context.displayer.display("Characters")
            if not self._context.repository.characters: 
                self._context.displayer.display("None created. Use 'create char'.")
                return
            for name, char in self._context.repository.characters.items(): 
                stats = f"{char.name} | HP: {char.health}, Armor: {char.armor}, ATK: {char.attack_power}"
                self._context.displayer.display(f"[{name}] {stats}")
                
        elif category == "item":
            self._context.displayer.display("Items")
            if not self._context.repository.items: 
                 self._context.displayer.display("None created.")
                 return
            for name, item in self._context.repository.items.items(): 
                bonus = getattr(item, 'attack_bonus', getattr(item, 'armor_bonus', 'N/A'))
                self._context.displayer.display(f"[{name}] {item.name} (Bonus: {bonus})")
        else:
            self._context.displayer.display(f"Error: Unknown category '{category}'")

class CreateCommand(ICommand):
    def __init__(self, context: GameContext):
        self._context = context
    @property
    def name(self) -> str: return "create"
    @property
    def description(self) -> str: return "create <char|item> - Creates an object."

    def execute(self, args: list):
        if not args or args[0].lower() != "char":
             self._context.displayer.display("Usage: create char")
             return

        try:
            name = input("Enter name (one word): ")
            hp = int(input("Enter HP: "))
            armor = int(input("Enter Armor: "))
            attack = int(input("Enter Attack: "))
            
            new_char = Warrior(name, hp, armor=armor, attack_power=attack)
            self._context.repository.characters[name.lower()] = new_char 
            self._context.displayer.display(f"Warrior '{name}' created.")
            
        except Exception as e:
             self._context.displayer.display(f"Error during input: {e}")

class ActCommand(ICommand):
    def __init__(self, context: GameContext):
        self._context = context
    @property
    def name(self) -> str: return "act"
    @property
    def description(self) -> str: return "act <attack|heal> <actor> <target>"

    def execute(self, args: list):
        try:
            action = args[0].lower()
            actor_name = args[1].lower()
            target_name = args[2].lower()
            
            actor = self._context.repository.characters[actor_name] 
            target = self._context.repository.characters[target_name] 
        except (IndexError, KeyError):
            self._context.displayer.display("Usage: act <attack|heal|ability> <actor_name> <target_name>")
            return

        if action == "attack":
            base_damage = actor.attack_power
            # Strategy Pattern 
            current_strategy = FireAttack() 
            msg = current_strategy.execute_attack(actor, target, base_damage)
            self._context.displayer.display(msg)
        elif action == "heal":
            amount = 15
            msg = actor.heal(amount)
            self._context.displayer.display(msg)
        else:
            self._context.displayer.display(f"Error: Unknown action '{action}'")

# Memento/State Commands
class DefendCommand(ICommand):
    def __init__(self, context: GameContext):
        self._context = context
    @property
    def name(self) -> str: return "defend"
    @property
    def description(self) -> str: return "defend <char> - Enters defensive state."

    def execute(self, args: list):
        char = self._context.repository.characters[args[0].lower()] 
        msg = char.set_state(DefendingState())
        self._context.displayer.display(msg)

class SnapshotCommand(ICommand):
    def __init__(self, context: GameContext):
        self._context = context
    @property
    def name(self) -> str: return "snapshot"
    @property
    def description(self) -> str: return "snapshot <char> <slot> - Saves char state."

    def execute(self, args: list):
        char_name, slot = args[0].lower(), args[1].lower()
        char = self._context.repository.characters[char_name] 
        self._context.caretaker.save_snapshot(char, slot)
        self._context.displayer.display(f"Snapshot saved for {char.name} in slot '{slot}'.")

class RestoreCommand(ICommand):
    def __init__(self, context: GameContext):
        self._context = context
    @property
    def name(self) -> str: return "restore"
    @property
    def description(self) -> str: return "restore <char> <slot> - Restores char state."

    def execute(self, args: list):
        char_name, slot = args[0].lower(), args[1].lower()
        char = self._context.repository.characters[char_name] 
        
        if self._context.caretaker.restore_snapshot(char, slot):
            self._context.displayer.display(f"{char.name} restored from slot '{slot}'.")
        else:
            self._context.displayer.display(f"Error: Slot '{slot}' not found.")