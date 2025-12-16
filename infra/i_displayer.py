
from abc import ABC, abstractmethod

class IDisplayer(ABC):
    # Abstraction for any display service.
    # Core and CLI will depend on this, not on a concrete print().
    @abstractmethod
    def display(self, message: str):
        pass