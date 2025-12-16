
from .i_command import ICommand
from infra.i_displayer import IDisplayer
from core.text_system.builder import TextBuilder
from core.text_system.elements import Container, Header, Paragraph, Link, Image

class TextContext:
    def __init__(self, displayer: IDisplayer, builder: TextBuilder): 
        self.builder = builder 
        self.current_node = self.builder.get_document()
        self.displayer = displayer

class PwdCommand(ICommand):
    def __init__(self, context: TextContext):
        self._context = context
    
    @property 
    def name(self) -> str: return "pwd"
    
    @property 
    def description(self) -> str: return "Prints the path to the current element."

    def execute(self, args: list):
        if '--whole' in args:
            content = self._context.builder.document.render()
            self._context.displayer.display("\nFULL DOCUMENT")
        else:
            content = self._context.builder.current_component.render()
            self._context.displayer.display("\nCURRENT COMPONENT")
            
        self._context.displayer.display(content)

class UpCommand(ICommand):
    def __init__(self, context: TextContext):
        self._context = context
    
    @property 
    def name(self) -> str: return "up"
    
    @property 
    def description(self) -> str: return "Moves to the parent element."

    def execute(self, args: list):
        if self._context.current_node.parent:
            self._context.current_node = self._context.current_node.parent
            name = getattr(self._context.current_node, 'title', 'Document')
            self._context.displayer.display(f"Moved up to: {name}")
        else:
            self._context.displayer.display("Already at the root.")

class PrintCommand(ICommand):
    def __init__(self, context: TextContext):
        self._context = context
    
    @property 
    def name(self) -> str: return "print"
    
    @property 
    def description(self) -> str: return "Prints element. [--whole] prints all."

    def execute(self, args: list):
        if "--whole" in args:
            self._context.displayer.display(self._context.builder.get_document().render())
        else:
            self._context.displayer.display(self._context.current_node.render())

class AddCommand(ICommand):
    def __init__(self, context: TextContext):
        self._context = context
    
    @property 
    def name(self) -> str: return "add"
    
    @property 
    def description(self) -> str: return "add <type> - Adds a new element."

    def execute(self, args: list):
        if not isinstance(self._context.current_node, Container):
            self._context.displayer.display("Error: Can only add elements to a Container (Document or Header).")
            return
        
        if not args:
            self._context.displayer.display("Error: Usage: add <type> (e.g., 'header', 'p')")
            return

        elem_type = args[0].lower()
        
        try:
            if elem_type == "header":
                level = int(input("Enter level (1, 2...): "))
                title = input("Enter title: ")
                new_elem = Header(level, title)
            elif elem_type == "p":
                text = input("Enter paragraph text: ")
                new_elem = Paragraph(text)
            elif elem_type == "link":
                text = input("Enter link text: ")
                url = input("Enter link URL: ")
                new_elem = Link(text, url)
            else:
                self._context.displayer.display(f"Error: Unknown element type '{elem_type}'")
                return
                
            self._context.current_node.add(new_elem)
            self._context.displayer.display(f"Added {elem_type} to {getattr(self._context.current_node, 'title', 'current node')}.")
        except Exception as e:
            self._context.displayer.display(f"Error during input: {e}")