from Automata.automata_parser_helpers import *

from Regex.regex import *

from collections.abc import Callable


class RegexParserException(Exception):
    pass


class RegexParser:
    def __init__(self, input_file: str):
        self.input_file = open(input_file, 'r')

        self.alphabet: set[str] = set()
        self.regex_str: str = ""
        self.tests: list[str] = []

        self.section_parsers: dict[str, Callable[[list[str]], None]] = {
            '@alphabet': self.parse_alphabet,
            '@input': self.parse_input,
            '@tests': self.parse_test
        }
        self.tags: set[str] = {
            '@empty_string'
        }

    def __del__(self):
        self.input_file.close()

    def is_regex_section(self, token: str) -> bool:
        return token in self.section_parsers.keys()

    def is_regex_tag(self, token: str) -> bool:
        return token in self.tags

    def parse_alphabet(self, tokens: list[str]) -> None:
        for token in tokens:
            self.alphabet.add(parse_token(token))

    def parse_input(self, tokens: list[str]) -> None:
        if len(tokens) != 1:
            raise RegexParserException(f"Regex expression contains whitespaces.")

        self.regex_str = parse_token(tokens[0])

    def parse_test(self, tokens: list[str]) -> None:
        if len(tokens) != 1:
            raise RegexParserException(f"Multiple regex tests are not allowed on the same line.")

        if tokens[0] == '@empty_string':
            self.tests.append('')
        else:
            self.tests.append(parse_token(tokens[0]))

    def parse(self) -> tuple[Regex, list[str]]:
        current_section: str = ''
        for line in self.input_file:
            tokens = strip_whitespaces(line).split()
            if not tokens:
                continue

            first_token: str = parse_token(tokens[0])
            if self.is_regex_section(first_token):
                if len(tokens) == 1:
                    current_section = first_token
                    continue
                else:
                    raise RegexParserException(f"Unexpected symbols after section: {first_token}.")

            try:
                self.section_parsers[current_section](tokens)
            except KeyError:
                raise RegexParserException(f"Invalid section: {tokens}.")

        return Regex(
            self.alphabet,
            self.regex_str
        ), self.tests