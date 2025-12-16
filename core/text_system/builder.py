
from .elements import Document
from .factories import ITextFactory, PlainTextFactory 
from typing import Optional

class TextBuilder:
    _instance: Optional['TextBuilder'] = None
  
    def __init__(self, title: str, factory: ITextFactory):
        if TextBuilder._instance is not None:
            raise Exception("Singleton TextBuilder is already existing! Use TextBuilder.get_instance().")
            
        self.document = Document(title)
        self.current_container = self.document
        self.factory = factory # Store the factory dependency
        TextBuilder._instance = self # Store this instance

    @staticmethod
    def get_instance(title: str = "Default Document", factory: Optional[ITextFactory] = None) -> 'TextBuilder':
        #Static method to control the single instance access 
        if TextBuilder._instance is None:
            # If no factory is provided, uses the default PlainTextFactory
            if factory is None:
                factory = PlainTextFactory()
            
            # The constructor is called once to create the instance
            TextBuilder(title, factory)
        return TextBuilder._instance

    def add_header(self, level: int, title: str):
        # use the factory to create the Header object
        header = self.factory.create_header(level, title)
        
        self.current_container.add(header) 
        self.current_container = header 

    def add_paragraph(self, text: str):
        # use the factory to create the Paragraph object
        p = self.factory.create_paragraph(text)
        self.current_container.add(p)

    def add_link(self, text: str, url: str):
        # use the factory to create the Link object
        l = self.factory.create_link(text, url)
        self.current_container.add(l)

    def add_image(self, src: str):
        # use the factory to create the Image object
        i = self.factory.create_image(src)
        self.current_container.add(i)

    def go_to_document_level(self):
        self.current_container = self.document

    def get_document(self):
        return self.document