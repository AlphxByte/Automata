class RegexException(Exception):
    pass


class Regex:
    def __init__(self, alphabet: set[str], regex_str: str):
        self.alphabet: set[str] = alphabet
        self.regex_str: str = regex_str

        for symbol in self.regex_str:
            if symbol not in self.alphabet | {'*', '.', '|', '(', ')'}:
                raise RegexException(f"Invalid symbol: {symbol}.")

    def is_in_alphabet(self, symbol: str) -> bool:
        return symbol in self.alphabet