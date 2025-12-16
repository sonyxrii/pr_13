
from core.game_system.characters import Warrior, Hunter
from infra.i_displayer import IDisplayer
from infra.repository import Repository
from infra.persistence import JsonPersistenceService
from infra.genshin_api_client import GenshinAPIClient 
from .i_command import ICommand
import random # Needed for potential stat randomization

# Command Classes

class SaveCommand(ICommand):
    #Saves the current state to a file.
    def __init__(self, repo: Repository, service: JsonPersistenceService, displayer: IDisplayer):
        self._repo = repo
        self._service = service
        self._displayer = displayer
    
    @property
    def name(self) -> str: return "save"
    @property
    def description(self) -> str: return "Saves the current state to a file."

    def execute(self, args: list):
        try:
            self._service.save(self._repo)
            self._displayer.display("State saved successfully.")
        except Exception as e:
            self._displayer.display(f"Error saving state: {e}")

class LoadCommand(ICommand):
    #Loads the application state from the file.
    def __init__(self, repo: Repository, service: JsonPersistenceService, displayer: IDisplayer):
        self._repo = repo
        self._service = service
        self._displayer = displayer
    
    @property
    def name(self) -> str: return "load"
    @property
    def description(self) -> str: return "Loads the application state from file."

    def execute(self, args: list):
        new_repo = self._service.load()
        
        # Updates the content of the existing repository object
        # This is necessary because other contexts rely on the original object reference
        self._repo.__dict__.update(new_repo.__dict__)
        
        self._displayer.display("State loaded successfully.")

class FetchCharCommand(ICommand):
    #Fetches character data and creates a new Core object.
    def __init__(self, repo: Repository, api_client: GenshinAPIClient, displayer: IDisplayer):
        self._repo = repo
        self._client = api_client
        self._displayer = displayer
    
    @property
    def name(self) -> str: return "fetch"
    @property
    def description(self) -> str: return "fetch <name> - Fetches data and creates a new character."

    def execute(self, args: list):
        if not args:
            self._displayer.display("Usage: fetch <character_name>")
            return

        char_name = args[0].lower()
        
        self._displayer.display(f"Fetching data for {char_name}...")
        api_data = self._client.fetch_character_data(char_name)

        if not api_data:
            self._displayer.display(f"Error: Could not fetch data for {char_name}.")
            return
            
        if isinstance(api_data, dict) and 'name' in api_data:
            char_data_dict = api_data
        
        elif isinstance(api_data, dict) and char_name in api_data:
            char_data_dict = api_data[char_name]
            
        else:
            self._displayer.display(f"Error: Unexpected API response structure for {char_name}.")
            return
            
        # Get specific character data dict
        char_data = char_data_dict

        # Simplified mapping logic using rarity for random stats (as per methodology):
        rarity = char_data.get("rarity", 4)
        description = char_data.get("description", "No description available from API.")

        # Randomize base stats based on rarity (5-star is better than 4-star)
        base_hp = random.randint(100, 100 + rarity * 30)
        base_atk = random.randint(15, 15 + rarity * 8)
        base_armor = 5 + rarity * 2
        
        # Create the Core object
        new_char = Warrior(
            name=char_name.title(), 
            health=base_hp, 
            armor=base_armor, 
            attack_power=base_atk
        )
        
        # Assign the description
        new_char.description = description
        
        # Save to repository
        self._repo.characters[char_name.lower()] = new_char
        self._displayer.display(f"Character {char_name.title()} created.")