import sys
import os

from core.text_system.builder import TextBuilder
from core.text_system.factories import PlainTextFactory
from core.game_system.characters import Warrior, Hunter

from core.files_systems.file_app import FileApp
from cli.commands_text import TextContext 
from cli.commands_file import FileContext
from infra.console_displayer import ConsoleDisplayer
from infra.repository import Repository
from infra.persistence import JsonPersistenceService
from infra.genshin_api_client import GenshinAPIClient 

from cli.cli_facade import CLIFacade 
from cli.character_strategies import InformationStrategy, CreationStrategy
from cli.game_strategies import GameActionStrategy
from cli.file_strategies import FileManagerStrategy 
from cli.text_strategies import TextEditorStrategy
from cli.commands_common import SaveCommand, LoadCommand


def setup_cli_facade(displayer, repo, persistence_service) -> CLIFacade:
    cli_facade = CLIFacade(displayer)

    # Text Context 
    text_factory = PlainTextFactory() 
    text_builder = TextBuilder.get_instance("Integrated Document", text_factory)
    text_context = TextContext(displayer, text_builder)

    # File Context 
    file_app = FileApp()
    file_context = FileContext(file_app, displayer)
    cli_facade.use_strategy(InformationStrategy(repo, displayer))
    
    cli_facade.use_strategy(CreationStrategy(repo, displayer))

    cli_facade.use_strategy(GameActionStrategy(repo, displayer))
    
    cli_facade.use_strategy(FileManagerStrategy(file_context))
    
    cli_facade.use_strategy(TextEditorStrategy(text_context, displayer))
    
    cli_facade.use_strategy_for_command("save", SaveCommand(repo, persistence_service, displayer))
    cli_facade.use_strategy_for_command("load", LoadCommand(repo, persistence_service, displayer))
    
    return cli_facade


def main():
    
    # Create Infra Services and Load State
    displayer = ConsoleDisplayer()
    persistence_service = JsonPersistenceService("my_data.json")
    repo = persistence_service.load()
    
    # Configure the Faсade and register strategies
    cli_facade = setup_cli_facade(displayer, repo, persistence_service)

    # Start the Interactive loop 
    cli_facade.display("\nWelcome to the Integrated CLI System (Faсade & Strategy)")
    cli_facade.display("All commands are available immediately. Enter ‘help’ for a list of commands.")
    
    while True:
        try:
            user_input = input("> ")
            
            if user_input.lower() == 'exit':
                cli_facade.display("Exiting application.")
                break
            
            cli_facade.exec_command(user_input) 
            
        except EOFError:
            cli_facade.display("\nExiting application.")
            break
        except Exception as e:
            cli_facade.display(f"System Error: {type(e).__name__}: {e}")

if __name__ == "__main__":
    main()