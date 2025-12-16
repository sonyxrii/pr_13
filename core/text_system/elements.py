
from abc import ABC, abstractmethod

# 1. Abstraction (The "Interface") 
class TextElement(ABC):
    def __init__(self):
        self.parent = None
        
    @abstractmethod
    def render(self):
        pass

# 2. Base Categories 
class Leaf(TextElement):
    def __init__(self, content):
        super().__init__() # Call parent __init__
        self.content = content
    
    def render(self):
        return self.content

class Container(TextElement):
    def __init__(self):
        super().__init__() # Call parent __init__
        self.children = []
    
    def add(self, element: TextElement):
        element.parent = self
        self.children.append(element)
    
    def render(self):
        rendered_text = ""
        for child in self.children:
            rendered_text += child.render()
        return rendered_text

# 3. Concrete Classes (no changes here) 

class Paragraph(Leaf):
    def render(self):
        return f"{self.content}\n"

class Link(Leaf):
    def __init__(self, text, url):
        super().__init__(text)
        self.url = url
    
    def render(self):
        return f"{self.content} ({self.url})"

class Image(Leaf):
    def render(self):
        return f"[Image: {self.content}]\n"

class Header(Container):
    def __init__(self, level, title):
        super().__init__()
        self.level = level
        self.title = title
    
    def render(self):
        header_line = f"{'#' * self.level} {self.title}\n"
        children_text = super().render()
        return header_line + children_text

class Document(Container):
    def __init__(self, title):
        super().__init__()
        self.title = title
    
    def render(self):
        doc_header = f" Document: {self.title} \n"
        children_text = super().render()
        return doc_header + children_text