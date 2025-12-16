
import pytest
from core.text_system.builder import TextBuilder
from core.text_system.factories import PlainTextFactory
from core.game_system.characters import Warrior
from core.text_system.elements import Document 
from core.presentation_service import PresentationService
import random

@pytest.fixture(scope="session")
def integration_builder_setup():
    factory = PlainTextFactory()
    return TextBuilder.get_instance("Integration Doc", factory)

def test_character_card_rendering(clean_text_builder):
    # ARRANGE
    clean_text_builder.document.title = "MEGATRON CARD"

    mock_warrior = Warrior(
        name="Megatron",
        health=100,
        armor=10,
        attack_power=25
    )
    mock_warrior.description = "The mighty warrior Megatron."

    # ACT
    result = PresentationService.render_character_card(mock_warrior) 

    # ASSERT 
    assert "Document: MEGATRON CARD" in result 
    assert "Description: The mighty warrior Megatron." in result
    assert "ATK: 25" in result