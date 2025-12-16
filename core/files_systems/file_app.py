
from .file_states import AppState, DirectoryState

class FileApp:
    #Context for the State Pattern. 
    # It maintains the current state and delegates requests to it.

    def __init__(self):
        # Initial state is DirectoryState
        self.state: AppState = DirectoryState(self)
        
    def transition_to(self, new_state: AppState):
        # Allows the state machine to transition.
        self.state = new_state

    def process_command(self, command: str, args: list) -> str:
        # Delegates command handling to the current state.
        return self.state.handle_command(command, args)
        
    def get_current_view(self) -> str:
        # Delegates content rendering to the current state.
        return self.state.get_display_content()