
import pytest
from core.game_system.characters import Warrior, Hunter
from core.text_system.builder import TextBuilder
from core.text_system.factories import PlainTextFactory

@pytest.fixture(scope="session")
def simple_text_builder():
    factory = PlainTextFactory()
    return TextBuilder.get_instance("Test Core Doc", factory)

# Tests for Character 

def test_warrior_initial_stats():
    # Arrange & Act
    w = Warrior("Melvin", 140, 30, 50)
    
    # Assert
    assert w.name == "Melvin"
    assert w.health == 140
    assert w.attack_power == 50

def test_warrior_attack_mechanic():
    # Arrange
    attacker = Warrior("Attacker", 140, 0, 50) # 50 attack
    defender = Warrior("Defender", 140, 30, 0) # 30 armor
    
    # Act
    # Formula: 50 (attack) - 30 (armor) = 20 damage
    attacker.attack(defender)
    
    # Assert
    # 140 hp - 20 damage = 120 hp
    assert defender.health == 120
def test_hunter_ability_ignores_armor():
    # Arrange
    hunter = Hunter("Cookie", 100, 0, 20)  
    # The tank has a lot of armor (100), normal attack would deal 0 dmg
    tank = Warrior("Banger", 100, 100, 0) 
    
    # Act
    # Hunter ability (20 damage) should ignore armor
    hunter.use_ability(tank)
    
    # Assert
    assert tank.health == 80 # 100 - 20 = 80

# Tests for Text System

def test_text_builder_structure(clean_text_builder):
    # Arrange
    builder = clean_text_builder 
    
    # Act
    builder.document.title = "Test Core Doc" 
    builder.add_header(1, "Test Structure")
    builder.add_paragraph("Hello World")
    doc = builder.get_document()
    result = doc.render()

    # Assert 
    assert "Document: Test Core Doc" in result
    assert "# Test Structure" in result
    assert "Hello World" in result