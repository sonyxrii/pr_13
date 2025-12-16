from typing import Dict, Callable
from cli.i_command_strategy import ICommandStrategy
from cli.commands_text import PrintCommand, TextContext, PwdCommand, AddCommand, UpCommand 
from core.command_models import CommandArg
from infra.i_displayer import IDisplayer

class TextEditorStrategy(ICommandStrategy):
    """Strategy for controlling the text editor. """
    def __init__(self, text_context: TextContext, displayer: IDisplayer):
        self._context = text_context
        self._displayer = displayer
        
        self._pwd_command = PwdCommand(text_context)
        self._up_command = UpCommand(text_context)
        self._print_command = PrintCommand(text_context)
        self._add_command = AddCommand(text_context)
        
    def get_strategy_name(self) -> str: return "Text Editor"

    def get_commands(self) -> Dict[str, Callable]:
        return {
            'pwd': self.execute_pwd,
            'add': self.execute_add,
            'print': self.execute_print,
            'add': self.execute_add,
        }

    def execute_pwd(self, args: CommandArg):
        """Displays the current path in the document structure (pwd)."""
        self._pwd_command.execute(args.args)
    
    def execute_up(self, args: CommandArg):
        """Moves one level up in the document structure (up)."""
        self._up_command.execute(args.args)

    def execute_print(self, args: CommandArg):
        """Outputs the content of the current element or the whole document (print [--whole])."""
        self._print_command.execute(args.args)
        
    def execute_add(self, args: CommandArg):
        """Adds a new component (header/p) to the document (add <type>)."""
        self._add_command.execute(args.args)