class Command:
    """Encapsulates a single command with its behavior."""
    def __init__(self, name, description, handler):
        self.name = name
        self.description = description
        self.handler = handler

    def execute(self, *args):
        return self.handler(*args)
