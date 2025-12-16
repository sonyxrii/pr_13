
from typing import Dict, Callable
from infra.i_displayer import IDisplayer
from infra.repository import Repository
from core.command_models import CommandArg
from .i_command_strategy import ICommandStrategy
from core.game_system.characters import Warrior, Character

def mock_fetch_and_create(name):
    """Simulates API fetch and character creation."""
    hp = 200
    if name == 'jean': hp = 250
    return Warrior(name.title(), hp, 15, 30, description=f"An entity named {name.title()}.")

# Information Strategy
class InformationStrategy(ICommandStrategy):
    """Strategy for listing and getting detailed information about characters."""
    def __init__(self, repo: Repository, displayer: IDisplayer):
        self.repo = repo
        self.displayer = displayer

    def get_strategy_name(self) -> str: return "Character Information"

    def get_commands(self) -> Dict[str, Callable]:
        return {
            'list': self.list_all,
            'info': self.get_info,
        }

    def list_all(self, args: CommandArg):
        """Updates and displays a list of all available characters."""
        self.displayer.display("\nCharacters in Repository")
        if not self.repo.characters:
            self.displayer.display("  (Repository is empty. Use 'create' or 'fetch'.)")
            return
        for key, char in self.repo.characters.items():
            self.displayer.display(f"  [{key:<5}] HP: {char.health}, ATK: {char.attack_power}")

    def get_info(self, args: CommandArg):
        """Outputs detailed information and image link for a character."""
        char_name = args.args[0] if args.args else args.options.get('--id')
        if not char_name:
            self.displayer.display("Usage: info <name> or info --id=<name>")
            return
        
        char = self.repo.characters.get(char_name.lower())
        if char:
            self.displayer.display(f"\n--- Details for {char.name} ---")
            self.displayer.display(f"Description: {char.description}")
            self.displayer.display(f"Stats: HP {char.health}, Armor {char.armor}, ATK {char.attack_power}")
            self.displayer.display(f"Image Link: [http://art-server.com/char/{char.name.lower()}]") 
        else:
            self.displayer.display(f"Character {char_name} not found.")

# Creation Strategy
class CreationStrategy(ICommandStrategy):
    """Strategy for creating and fetching new characters."""
    def __init__(self, repo: Repository, displayer: IDisplayer):
        self.repo = repo
        self.displayer = displayer

    def get_strategy_name(self) -> str: return "Character Creation"

    def get_commands(self) -> Dict[str, Callable]:
        return {
            'create': self.create_character_dialog,
            'fetch': self.fetch_and_add,
        }

    def create_character_dialog(self, args: CommandArg):
        """Creates a new character through an interactive user dialogue."""
        self.displayer.display("\nInteractive Creation")
        try:
            name = input("Name: ")
            hp = int(input("HP: "))
            armor = int(input("Armor: "))
            attack = int(input("Attack: "))
            
            char = Warrior(name, hp, armor, attack, description="User-created entity.")
            self.repo.characters[name.lower()] = char
            self.displayer.display(f"Character {name} created successfully and ready to be saved.") 
        except ValueError:
            self.displayer.display("Invalid input for HP/stats.")

    def fetch_and_add(self, args: CommandArg):
        """Downloads character information from a server and adds it (fetch <name>)."""
        char_name = args.args[0].lower() if args.args else None
        if not char_name:
             self.displayer.display("Usage: fetch <character_name>")
             return
             
        char = mock_fetch_and_create(char_name)
        self.repo.characters[char_name] = char
        self.displayer.display(f"Character {char.name} fetched and added to repository.")