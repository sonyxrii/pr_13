
class Repository:
    #A simple data container that holds the application state.
    #This is what we will serialize to JSON.

    def __init__(self):
        # only save game state, as requested by methodology
        self.characters = {}
        self.items = {}