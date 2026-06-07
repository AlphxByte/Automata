class Variable:
    def __init__(self, name: str = ""):
        self.name: str = name

    def __str__(self):
        return self.name

    def __eq__(self, other):
        if isinstance(other, Variable):
            return self.name == other.name
        if isinstance(other, str):
            return self.name == other

        return NotImplemented

    def __hash__(self):
        return hash(self.name)