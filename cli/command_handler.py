from .i_command import ICommand
from infra.i_displayer import IDisplayer

class CommandHandler:

    def __init__(self, displayer: IDisplayer):
        self._modes = {} 
        self._global_commands = {} 
        self._displayer = displayer
        self.current_mode = None

    def register_mode(self, mode_name: str):
        self._modes[mode_name] = {}
        if not self.current_mode:
            self.current_mode = mode_name
    
    def register_command(self, mode_name: str, cmd_name: str, command: ICommand):
        if mode_name in self._modes:
            self._modes[mode_name][cmd_name] = command

    def register_global_command(self, cmd_name: str, command: ICommand):
        self._global_commands[cmd_name] = command

    def _switch_mode(self, new_mode_name: str):
        if new_mode_name in self._modes:
            self.current_mode = new_mode_name
            self._displayer.display(f"Mode switched to: {new_mode_name.title()}")
        else:
            self._displayer.display(f"Error: Unknown mode '{new_mode_name}'.")

    def _execute_command(self, cmd_name: str, args: list):
        if cmd_name in self._global_commands:
            self._global_commands[cmd_name].execute(args)
            return

        if self.current_mode and cmd_name in self._modes[self.current_mode]:
            self._modes[self.current_mode][cmd_name].execute(args)
            return
            
        self._displayer.display(f"Error: Unknown command '{cmd_name}'. Type 'help'.")


    def print_help(self):
        self._displayer.display("Available commands:")
        self._displayer.display("\n Global Commands (Available Everywhere)")
      
        self._displayer.display("  mode <name>  - Switches execution mode (text/game).")
        self._displayer.display("  help         - Shows this help message.")
        self._displayer.display("  exit         - Exits the application.")
        for name, cmd in self._global_commands.items():
            self._displayer.display(f"  {name:<12} - {cmd.description}")

        if self.current_mode:
            self._displayer.display(f"\n {self.current_mode.title()} Commands")
            for name, cmd in self._modes[self.current_mode].items():
                self._displayer.display(f"  {name:<12} - {cmd.description}")

    def start_loop(self):
        self._displayer.display(f"Starting interactive mode in {self.current_mode.title()} mode. Type 'help' for commands, 'exit' to quit.")
        while True:
            try:
                user_input = input(f"({self.current_mode})> ")
                if not user_input: continue
                
                parts = user_input.split()
                cmd_name = parts[0].lower()
                args = parts[1:]

                if cmd_name == "exit":
                    self._displayer.display("Exiting...")
                    break
                
                if cmd_name == "help":
                    self.print_help()
                    continue
                
                if cmd_name == "mode":
                    if len(args) == 1:
                        self._switch_mode(args[0].lower())
                    else:
                        self._displayer.display("Usage: mode <text | game>")
                    continue

                self._execute_command(cmd_name, args)
            
            except Exception as e:
                self._displayer.display(f"An error occurred: {type(e).__name__}: {e}")