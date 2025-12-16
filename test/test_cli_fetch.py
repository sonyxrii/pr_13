
import pytest
from unittest.mock import patch, MagicMock
from cli.commands_game import GameContext, LsCommand
from cli.commands_common import FetchCharCommand
from infra.repository import Repository
from core.game_system.characters import Warrior

MOCK_API_DATA = {"klee": {"name": "Klee", "rarity": 5, "description": "Spark Knight"}} 

@patch('infra.genshin_api_client.GenshinAPIClient.fetch_character_data')
def test_fetch_command_creates_character(mock_fetch, mock_displayer):

    repo = Repository()

    mock_api_client_instance = MagicMock()
    mock_fetch.return_value = MOCK_API_DATA
    mock_api_client_instance.fetch_character_data.return_value = MOCK_API_DATA 

    cmd = FetchCharCommand(repo, mock_api_client_instance, mock_displayer)

    cmd.execute(["klee"])

    assert "klee" in repo.characters
    assert repo.characters["klee"].attack_power > 0