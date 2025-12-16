
from .i_displayer import IDisplayer

class ConsoleDisplayer(IDisplayer):
  
    def display(self, message: str):
        print(message)