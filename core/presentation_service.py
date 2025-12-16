
from core.text_system.builder import TextBuilder
from core.game_system.characters import Character 
from core.text_system.factories import PlainTextFactory

class PresentationService:
    #Renders core objects into a structured text document 
    @staticmethod
    def render_character_card(char: Character) -> str:
        #Uses TextBuilder to build a detailed card for a Character object.
        
        # 1. Use dynamic name for the document title
        builder = TextBuilder.get_instance(f"{char.name.upper()} CARD", PlainTextFactory())
        
        # 2. Build the card structure using TextBuilder API
        builder.add_header(1, char.name.upper())
        builder.add_paragraph(f"Description: {char.description}")
        builder.add_paragraph("-" * 20)
        builder.go_to_document_level()
 
        builder.add_header(2, "Stats")
        builder.add_paragraph(f"HP: {char.health} | ARMOR: {char.armor} | ATK: {char.attack_power}")
        builder.go_to_document_level()
        
        return builder.get_document().render()