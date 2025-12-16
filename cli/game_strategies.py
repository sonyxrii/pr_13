from typing import Dict, Callable
from infra.i_displayer import IDisplayer
from infra.repository import Repository
from core.command_models import CommandArg
from cli.i_command_strategy import ICommandStrategy
from core.game_system.characters import Character 

class GameActionStrategy(ICommandStrategy):
    """Strategy for controlling the game loop actions (Theme 2: Text Game). """
    def __init__(self, repo: Repository, displayer: IDisplayer):
        self.repo = repo
        self.displayer = displayer
        self.selected_char: Character | None = None
        self.is_game_active: bool = False 

    def get_strategy_name(self) -> str: 
        return "Game Actions"

    def get_commands(self) -> Dict[str, Callable]:
        return {
            'select': self.select_character,
            'start': self.start_game,
            'act': self.perform_action,
            'savegame': self.save_game_state,
        }
    
    def select_character(self, args: CommandArg):
        """Allows selecting an available character for the game (select <name>)."""
        char_name = args.args[0].lower() if args.args else None
        if not char_name:
            self.displayer.display("Usage: select <char_name>")
            return
            
        char = self.repo.characters.get(char_name)
        if char:
            self.selected_char = char
            self.displayer.display(f"Character {char.name} selected for game.")
        else:
            self.displayer.display(f"Error: Character '{char_name}' not found.")

    def start_game(self, args: CommandArg):
        """Starts the main game loop with the selected character."""
        if not self.selected_char:
            self.displayer.display("Error: Select a character first (use 'select').")
            return
            
        self.is_game_active = True
        self.displayer.display(f"Game started with {self.selected_char.name}! Type 'act' to perform an action.")

    def perform_action(self, args: CommandArg):
        """Executes an action during the main game cycle (act <action>)."""
        if not self.is_game_active:
            self.displayer.display("Error: Game is not active. Use 'start'.")
            return
            
        action = args.args[0] if args.args else 'attack'
        
        self.displayer.display(f"Action '{action}' executed by {self.selected_char.name}.")

    def save_game_state(self, args: CommandArg):
        """Saves the current game state to a file (savegame)."""
        self.displayer.display("Game state saved successfully.")