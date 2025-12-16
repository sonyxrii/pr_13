
import pytest
from infra.i_displayer import IDisplayer
from core.text_system.builder import TextBuilder 
from core.text_system.factories import PlainTextFactory 
from cli.commands_game import GameContext

class MockDisplayer(IDisplayer):
    def __init__(self):
        self.messages = []
    def display(self, message: str):
        self.messages.append(message)

@pytest.fixture
def mock_displayer():
    return MockDisplayer()

@pytest.fixture
def clean_text_builder():

    factory = PlainTextFactory()
    
    builder = TextBuilder.get_instance("GLOBAL BUILDER", factory)

    yield builder
    
    TextBuilder._instance = None
    

    