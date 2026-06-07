from Automata.automata_parser_helpers import *
from Automata.state import *

from abc import abstractmethod, ABC
from collections.abc import Callable

class AutomataParserException(Exception):
    pass


class AutomataParser(ABC):
    def __init__(self, input_file_path: str):
        self.input_file = open(input_file_path, "r")

        self.states: set[State] = set()
        self.alphabet: set[str] = set()
        self.start_state: State = State()
        self.final_states: set[State] = set()
        self.input_words: list[str] = []

        self.section_parsers: dict[str, Callable[[list[str]], None]] = {
            '@states': self.parse_state,
            '@alphabet': self.parse_alphabet,
            '@transitions': self.parse_transition,
            '@start_state': self.parse_start_state,
            '@final_states': self.parse_final_states,
            '@input_words': self.parse_input_words
        }
        self.tags: set[str] = {
            '@empty_string'
        }

    def __del__(self):
        self.input_file.close()

    def is_automata_section(self, token: str) -> bool:
        return token in self.section_parsers.keys()

    def is_automata_tag(self, token: str) -> bool:
        return token in self.tags

    def parse_state(self, tokens: list[str]) -> None:
        for token in tokens:
            self.states.add(State(parse_token(token)))

    def parse_alphabet(self, tokens: list[str]) -> None:
        for token in tokens:
            self.alphabet.add(parse_token(token))

    def parse_start_state(self, tokens: list[str]) -> None:
        if len(tokens) != 1:
            raise AutomataParserException(f'Multiple start states are not allowed.')
        if self.start_state.symbol != '':
            raise AutomataParserException(f'Multiple start states are not allowed.')

        self.start_state = State(parse_token(tokens[0]))

    def parse_final_states(self, tokens: list[str]) -> None:
        for token in tokens:
            self.final_states.add(State(parse_token(token)))

    def parse_input_words(self, tokens: list[str]) -> None:
        if len(tokens) != 1:
            raise AutomataParserException(f'Multiple input words are not allowed on the same line.')

        if tokens[0] == '@empty_string':
            self.input_words.append('')
        else:
            self.input_words.append(tokens[0])

    @abstractmethod
    def parse_transition(self, tokens: list[str]) -> None:
        raise NotImplementedError

    @abstractmethod
    def parse(self):
        current_section: str = ''
        for line in self.input_file:
            tokens = strip_whitespaces(line).split()
            if not tokens:
                continue

            first_token: str = parse_token(tokens[0])
            if self.is_automata_section(first_token):
                if len(tokens) == 1:
                    current_section = first_token
                    continue
                else:
                    raise AutomataParserException(f"Unexpected symbols after section: {first_token}.")

            try:
                self.section_parsers[current_section](tokens)
            except KeyError:
                raise AutomataParserException(f"Invalid section: {tokens}.")

        return (
            self.states,
            self.alphabet,
            self.start_state,
            self.final_states,
            self.input_words
        )