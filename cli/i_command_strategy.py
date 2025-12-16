from abc import ABC, abstractmethod
from typing import Dict, Callable
from core.command_models import CommandArg

class ICommandStrategy(ABC):
    #Abstract Strategy Interface for grouping related commands
    @abstractmethod
    def get_commands(self) -> Dict[str, Callable[[CommandArg], None]]:
        #Returns a dictionary of available command names and their execution methods.
        pass
    
    @abstractmethod
    def get_strategy_name(self) -> str:
        #Returns the name of this strategy group 
        pass
