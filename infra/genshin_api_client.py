
import requests
from .i_api_client import IAPIClient

class GenshinAPIClient(IAPIClient):
    def __init__(self, base_url: str = "https://genshin.jmp.blue/"):
        self.base_url = base_url
    
    def fetch_character_data(self, character_name: str = None) -> dict:
        #Fetches data for a specific character or all characters
        try:
            if character_name:
                url = f"{self.base_url}/characters/{character_name}"
            else:
                url = f"{self.base_url}/characters/all"
                
            response = requests.get(url, timeout=5)
            response.raise_for_status() # Raise exception for bad status codes
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API Error: Could not fetch data. {e}")
            return {}