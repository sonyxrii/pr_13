
from abc import ABC, abstractmethod

class IAPIClient(ABC):
    #Abstraction for external data fetching services
    @abstractmethod
    def fetch_character_data(self, character_name: str = None) -> dict:
        pass