from typing import List, Dict, Callable
from core.command_models import CommandArg
from infra.i_displayer import IDisplayer
from .i_command_strategy import ICommandStrategy

class CLIFacade:
    #Facade for the entire Command Line Interface system. 
    #It simplifies interaction with the command parsing and execution logic.
    def __init__(self, displayer: IDisplayer):
        self._displayer = displayer
        # Stores strategies 
        self._strategies: Dict[str, ICommandStrategy] = {}
        # Stores all executable commands for quick lookup
        self._all_commands: Dict[str, ICommandStrategy] = {} 

    def use_strategy(self, strategy: ICommandStrategy):
        # Registers a new command strategy
        strategy_name = strategy.get_strategy_name()
        self._strategies[strategy_name] = strategy
        
        # Register all commands from this strategy into the global map
        for cmd_name, method in strategy.get_commands().items():
            self._all_commands[cmd_name] = strategy


    def use_strategy_for_command(self, cmd_name: str, command_executor: Callable):
        # Registers a single command with a custom executor function
        class SingleCommandStrategy(ICommandStrategy):
            def get_strategy_name(self) -> str: return "Infrastructure"
            def get_commands(self) -> Dict[str, Callable]: return {cmd_name: lambda args: command_executor.execute(args.args)}
        
        single_strategy = SingleCommandStrategy()
        self.use_strategy(single_strategy)



    def _parse_args(self, raw_string: str) -> CommandArg:
        # Simplified implementation, as full parsing is complex.
        parts = raw_string.split()
        if not parts:
            return CommandArg("", [], {}, raw_string)

        command = parts[0].lower()
        args = []
        options = {}
        
        # Simple parsing for --options and positional arguments
        for part in parts[1:]:
            if part.startswith('--'):
                if '=' in part:
                    key, value = part.split('=', 1)
                    options[key] = value
                else:
                    options[part] = True 
            else:
                args.append(part)
                
        return CommandArg(command, args, options, raw_string)

    def exec_command(self, raw_string: str):
        # Executes the command based on the registered strategies.
        args_obj = self._parse_args(raw_string)
        cmd_name = args_obj.command

        if not cmd_name:
            return

        if cmd_name == 'help':
            return self._display_help()

        if cmd_name not in self._all_commands:
            self._displayer.display(f"Error: Unknown command '{cmd_name}'.")
            return

        # Strategy Pattern - Find the correct strategy instance for the command
        strategy = self._all_commands[cmd_name]
        
        # Execute the specific command method within that strategy
        try:
            # Get the method from the strategy's command map and execute it
            command_method = strategy.get_commands()[cmd_name]
            command_method(args_obj)
        except Exception as e:
            self._displayer.display(f"Execution Error in {strategy.get_strategy_name()}: {e}")


    def display(self, message: str):
        #Public display interface for the CLI
        self._displayer.display(message)

    def _display_help(self):
        #Displays all available commands grouped by strategy.
        self._displayer.display("\nAvailable Commands")
        
        infra_commands = []
        
        for name, strategy in self._strategies.items():
            if name == "Infrastructure":
                for cmd_name, method in strategy.get_commands().items():
                    infra_commands.append(f"  {cmd_name:<10}")
                continue
                
            self._displayer.display(f"\n[{name}]")
            for cmd_name, method in strategy.get_commands().items():
                self._displayer.display(f"  {cmd_name:<10} - {method.__doc__ or 'No description'}")
                
        if infra_commands:
            self._displayer.display("\n[Infrastructure]")
            self._displayer.display("".join(infra_commands))
            self._displayer.display("Type 'exit' to quit.")