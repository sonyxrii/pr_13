
from urllib import response
from .i_command import ICommand
from infra.i_displayer import IDisplayer
from core.files_systems.file_app import FileApp

class FileContext:
    """Context for File mode commands."""
    def __init__(self, file_app: FileApp, displayer: IDisplayer):
        self.file_app = file_app
        self.displayer = displayer

class FileInputCommand(ICommand):
    """A generic command that passes user input to the FileApp state machine."""
    def __init__(self, context: FileContext):
        self._context = context
    
    @property
    def name(self) -> str: return "cmd"
    @property
    def description(self) -> str: return "cmd <app_command> <args> - Passes command to the FileApp."

    def execute(self, args: list):
        if not args:
            self._context.displayer.display("Usage: filecmd <ls|open|edit|exit> [args]")
            return

        full_input_string = args[0].strip()
        
        parts = full_input_string.split(' ', 1)
        
        command = parts[0].lower() 
        cmd_args = [parts[1]] if len(parts) > 1 else []
        
        if len(parts) == 1 and command not in ['ls', 'exit', 'edit', 'quit']:
            pass 

        response = self._context.file_app.process_command(command, cmd_args)
        
        if response and not response.startswith('Error:') and not response.startswith('Directory mode: Unknown command'):
            self._context.displayer.display(f"[App Response]: {response}")

        self._context.displayer.display(self._context.file_app.get_current_view())