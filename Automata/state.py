class State:
    def __init__(self, symbol: str = ""):
        self.symbol: str = symbol

    def __str__(self):
        return self.symbol

    def __eq__(self, other):
        return self.symbol == other.symbol

    def __ne__(self, other):
        return not self.__eq__(other)

    def __hash__(self):
        return hash(self.symbol)