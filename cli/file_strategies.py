from typing import Dict, Callable
from cli.i_command_strategy import ICommandStrategy
from cli.commands_file import FileContext, FileInputCommand
from core.command_models import CommandArg

class FileManagerStrategy(ICommandStrategy):
    def __init__(self, file_context: FileContext):
        self._context = file_context
        self._file_input_command = FileInputCommand(file_context)

    def get_strategy_name(self) -> str: return "File Manager"

    def get_commands(self) -> Dict[str, Callable]:
        return {
            'filecmd': self.execute_file_command,
        }

    def execute_file_command(self, args: CommandArg):
        if not args.args:
            self._context.displayer.display("Usage: filecmd <ls|open|edit> [args]")
            return

        command_to_pass = ' '.join(args.args)
        
        cleaned_input_for_file_app = [command_to_pass] 
        
        self._file_input_command.execute(cleaned_input_for_file_app)