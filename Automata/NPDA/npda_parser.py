from Automata.NPDA.npda import *

from Automata.state import *

from Automata.automata_parser import AutomataParser
from Automata.automata_parser_helpers import *


'''
class NPDAParser(AutomataParser):
    def __init__(self, input_file: str):
        super().__init__(input_file)
        self.transitions: dict[tuple[State, str, str], set[tuple[State, tuple[str, ...]]]] = {}
        self.stack_alphabet: set[str] = set()
        self.npda_sections: set[str] = {
            '@stack_alphabet'
        }
        self.npda_tags: set[str] = {
            '@epsilon',
            '@bottom_marker',
        }

    def __del__(self):
        super().__del__()

    def is_automata_section(self, token: str) -> bool:
        return token in self.npda_sections or super().is_automata_section(token)

    def is_automata_tag(self, token: str) -> bool:
        return token in self.npda_tags or super().is_automata_tag(token)

    def parse_transition(self, tokens: list[str]) -> None:
        from_state: State = State(parse_token(tokens[0]))
        to_state: State = State(parse_token(tokens[1]))
        input_symbol: str = parse_token(tokens[2])
        pop_symbol: str = parse_token(tokens[3])
        push_symbols: list[str] = []

        for token in tokens[4:]:
            push_symbols.append(parse_token(token))

        if (from_state, input_symbol, pop_symbol) not in self.transitions:
            self.transitions[(from_state, input_symbol, pop_symbol)] = set()

        self.transitions[(from_state, input_symbol, pop_symbol)].add(
            (
                to_state,
                tuple(push_symbols)
            )
        )

    def parse_custom_sections(self, current_section: str, token: str) -> None:
        if current_section == '@stack_alphabet':
            self.stack_alphabet.add(token)

    def parse(self) -> tuple[NPDA, list[str]]:
        states, input_alphabet, start_state, final_states, input_words = super().parse()
        return NPDA(
            states,
            input_alphabet,
            self.stack_alphabet,
            self.transitions,
            start_state,
            final_states,
        ), input_words
'''

class NPDAParserException(Exception):
    pass


class NPDAParser(AutomataParser):
    def __init__(self, input_file: str):
        super().__init__(input_file)

        self.transitions: dict[tuple[State, str, str], set[tuple[State, tuple[str, ...]]]] = {}
        self.stack_alphabet: set[str] = set()

        self.section_parsers.update({
            '@stack_alphabet': self.parse_stack_alphabet
        })
        self.tags.update({
            '@epsilon',
            '@bottom_marker'
        })

    def __del__(self):
        super().__del__()

    def parse_stack_alphabet(self, tokens: list[str]) -> None:
        for token in tokens:
            self.stack_alphabet.add(parse_token(token))

    def parse_transition(self, tokens: list[str]) -> None:
        if len(tokens) < 4:
            raise NPDAParserException("Invalid transition format. The transition format is from_state to_state input_symbol pop_symbol push_symbols.")

        from_state: State = State(parse_token(tokens[0]))
        to_state: State = State(parse_token(tokens[1]))
        input_symbol: str = parse_token(tokens[2])
        pop_symbol: str = parse_token(tokens[3])
        push_symbols: list[str] = []

        for token in tokens[4:]:
            push_symbols.append(parse_token(token))

        if (from_state, input_symbol, pop_symbol) not in self.transitions:
            self.transitions[(from_state, input_symbol, pop_symbol)] = set()

        self.transitions[(from_state, input_symbol, pop_symbol)].add(
            (
                to_state,
                tuple(push_symbols)
            )
        )

    def parse(self) -> tuple[NPDA, list[str]]:
        states, input_alphabet, start_state, final_states, input_words = super().parse()
        return NPDA(
            states,
            input_alphabet,
            self.stack_alphabet,
            self.transitions,
            start_state,
            final_states,
        ), input_words