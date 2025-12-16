import pytest
from unittest.mock import patch
from cli.commands_text import TextContext, PwdCommand, AddCommand
from core.text_system.builder import TextBuilder 
from core.text_system.factories import PlainTextFactory 
from infra.i_displayer import IDisplayer 
from infra.repository import Repository
from core.game_system.characters import Warrior, Hunter
from cli.commands_game import GameContext, LsCommand

@pytest.fixture
def text_builder_setup():
    from core.text_system.builder import TextBuilder 
    from core.text_system.factories import PlainTextFactory
    factory = PlainTextFactory()
    return TextBuilder.get_instance("TestDoc", factory)

# Text Command Tests 

def test_pwd_command_root(mock_displayer, text_builder_setup):
    # Arrange
    context = TextContext(mock_displayer, text_builder_setup) 
    cmd = PwdCommand(context)
    
    # Act
    cmd.execute([])
    
    # Assert
    assert mock_displayer.messages[0] == "/"

def test_add_header_command(mock_displayer, text_builder_setup):
    # Arrange
    context = TextContext(mock_displayer, text_builder_setup)
    cmd = AddCommand(context)
    
    # Act
    with patch('builtins.input', side_effect=['1', 'My Header']):
        cmd.execute(['header'])
    
    # Assert
    assert "Added header" in mock_displayer.messages[-1]
    assert len(context.builder.get_document().children) > 0


# Game Command Tests 

def test_ls_command_empty(mock_displayer):
    # Arrange
    repo = Repository()
    context = GameContext(repo, mock_displayer)
    cmd = LsCommand(context)
    
    # Act
    cmd.execute(['char'])
    
    # Assert
    assert "None created" in mock_displayer.messages[1]

def test_ls_command_with_data(mock_displayer):
    # Arrange
    repo = Repository()
    # Manually add a character to the repo
    repo.characters["bot"] = Warrior("Bot", 100, 10, 10)
    context = GameContext(repo, mock_displayer)
    cmd = LsCommand(context)
    
    # Act
    cmd.execute(['char'])
    
    # Assert
    output = "".join(mock_displayer.messages)
    assert "[bot]" in output
    assert "HP: 100" in output