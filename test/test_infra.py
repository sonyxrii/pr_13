
import pytest
from unittest.mock import patch, MagicMock
from infra.repository import Repository
from core.game_system.characters import Warrior
from infra.persistence import JsonPersistenceService
from infra.i_api_client import IAPIClient
from infra.genshin_api_client import GenshinAPIClient

# This is the expected response structure we will mock
MOCK_CHAR_DATA = {
    "name": "Klee",
    "vision": "Pyro",
    "weapon": "Catalyst",
    "rarity": 5
}

def test_genshin_client_implements_interface():
    # ARRANGE
    # check if GenshinAPIClient is a concrete implementation of IAPIClient
    # This test will fail if GenshinAPIClient is missing or not inherited correctly.
    assert issubclass(GenshinAPIClient, IAPIClient)

@patch('requests.get')
def test_genshin_client_fetches_data(mock_get):
    # ARRANGE
    # 1. Configure the mock object to return a fake JSON response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"Klee": MOCK_CHAR_DATA}
    mock_get.return_value = mock_response

    # 2. Initialize client
    client = GenshinAPIClient("mock_url")
    
    # ACT
    data = client.fetch_character_data("Klee")
    
    # ASSERT
    # Check that the request was made and data was returned
    mock_get.assert_called_once()
    assert data["Klee"]["rarity"] == 5
