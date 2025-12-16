
import json
from .repository import Repository
from core.game_system.characters import Warrior, Hunter, Character
from core.game_system.items import Weapon, Armor

# A dictionary to map string names back to classes
CLASS_MAP = {
    "Warrior": Warrior,
    "Hunter": Hunter,
    "Weapon": Weapon,
    "Armor": Armor
}

class JsonPersistenceService:
    # Handles saving and loading the repository to/from a JSON file.

    def __init__(self, filepath: str):
        self._filepath = filepath

    def save(self, repo: Repository):
        # Serializes the repository to JSON.
        data_to_save = {
            "characters": {},
            "items": {}
        }
        
        # Convert objects to simple dicts 
        for name, char_obj in repo.characters.items():
            data_to_save["characters"][name] = char_obj.to_dict()
            
        for name, item_obj in repo.items.items():
            data_to_save["items"][name] = item_obj.to_dict()

        try:
            with open(self._filepath, 'w', encoding='utf-8') as f:
                json.dump(data_to_save, f, indent=4)
        except IOError as e:
            print(f"Error saving file: {e}") # This is one exception

    def load(self) -> Repository:
        # Deserializes the repository from JSON.
        repo = Repository()
        try:
            with open(self._filepath, 'r', encoding='utf-8') as f:
                data_from_file = json.load(f)
            
            # Rebuild Character objects from dicts
            for name, char_data in data_from_file.get("characters", {}).items():
                class_name = char_data.pop("class") # Get class name
                if class_name in CLASS_MAP:
                    cls = CLASS_MAP[class_name]
                    repo.characters[name] = cls.from_dict(char_data)

            # Rebuild Item objects from dicts
            for name, item_data in data_from_file.get("items", {}).items():
                class_name = item_data.pop("class")
                if class_name in CLASS_MAP:
                    cls = CLASS_MAP[class_name]
                    repo.items[name] = cls.from_dict(item_data)
                    
        except FileNotFoundError:
            return repo
        except IOError as e:
            print(f"Error loading file: {e}")
            return repo
            
        return repo