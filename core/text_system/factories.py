
from abc import ABC, abstractmethod
from .elements import Header, Paragraph, Link, Image

# Abstract Factory Interface 
class ITextFactory(ABC):
    #Abstract interface defining methods for creating all element types.
    @abstractmethod
    def create_header(self, level: int, title: str) -> Header:
        pass

    @abstractmethod
    def create_paragraph(self, content: str) -> Paragraph:
        pass

    @abstractmethod
    def create_link(self, text: str, url: str) -> Link:
        pass

class PlainTextFactory(ITextFactory):
    # A concrete factory that produces PlainText elements (our current implementation)
    def create_header(self, level: int, title: str) -> Header:
        # reuse the existing Header class
        return Header(level, title) 

    def create_paragraph(self, content: str) -> Paragraph:
        return Paragraph(content)

    def create_link(self, text: str, url: str) -> Link:
        return Link(text, url)