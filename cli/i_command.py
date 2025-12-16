
from abc import ABC, abstractmethod

class ICommand(ABC):
    # The interface for all commands.
    @property
    @abstractmethod
    def name(self) -> str: pass
    @property
    @abstractmethod
    def description(self) -> str: pass
    @abstractmethod
    def execute(self, args: list): pass