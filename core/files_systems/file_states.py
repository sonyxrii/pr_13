
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
from .file_models import FileNode

if TYPE_CHECKING:
    from .file_app import FileApp 

class AppState(ABC):
    # It defines the behavior for each mode
    def __init__(self, app: 'FileApp'):
        self.app = app
        
    @abstractmethod
    def handle_command(self, command: str, args: list) -> str:
        # Handles user commands based on the current mode.
        pass
        
    @abstractmethod
    def get_display_content(self) -> str:
        # Renders the main content for the console.
        pass

class DirectoryState(AppState):
    # Browse directories
    def handle_command(self, command: str, args: list) -> str:
        if command == 'ls':
            return "Current directory listing refreshed." 
        elif command == 'open':
            file_name = args[0] 
            if file_name == "test_file.txt":
                 self.app.transition_to(ViewState(self.app, FileNode("test_file.txt", False, content="Example File Content")))
                 return f"Opened file: {file_name}"
            return f"Error: File '{file_name}' not found."
        elif command == 'exit':
            return "Exiting..."
        return f"Directory mode: Unknown command {command}"
    
    def get_display_content(self) -> str:
        # Simplified file list view
        nodes = ["test_file.txt (File)", "my_folder (Dir)"]
        content = "\n".join(nodes)
        return "--- CURRENT DIRECTORY: C:\\\n" + content

class ViewState(AppState):
    # For viewing file content.
    def __init__(self, app: 'FileApp', file_node: FileNode):
        super().__init__(app)
        self.file = file_node
    
    def handle_command(self, command: str, args: list) -> str:
        if command == 'edit':
            # Transit to EditState
            self.app.transition_to(EditState(self.app, self.file))
            return f"Entered Edit mode for {self.file.name}"
        elif command == 'exit':
            self.app.transition_to(DirectoryState(self.app))
            return "Closed file, back to Directory mode."
        return f"View mode: Use 'edit' or 'exit'."

    def get_display_content(self) -> str:
        return f"--- VIEWING: {self.file.name} ---\n{self.file.content}"

class EditState(AppState):
    # Edit file content
    def __init__(self, app: 'FileApp', file_node: FileNode):
        super().__init__(app)
        self.file = file_node
    
    def handle_command(self, command: str, args: list) -> str:
        if command == 'save':
            # Saves current content
            return f"Saved changes to {self.file.name}"
        elif command == 'quit':
            self.app.transition_to(ViewState(self.app, self.file))
            return "Exited Edit mode without saving."
        elif command == 'add_text':
             # Modify content
            self.file.content += " " + " ".join(args)
            return f"Added text. Current content: {self.file.content[:30]}..."
        return "Edit mode: Use 'add_text', 'save' or 'quit'."
        
    def get_display_content(self) -> str:
        return f"--- EDITING: {self.file.name} ---\n{self.file.content}"