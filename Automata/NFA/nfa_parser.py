from Automata.NFA.nfa import *

from Automata.state import *

from Automata.automata_parser import AutomataParser
from Automata.automata_parser_helpers import *


class NFAParserException(Exception):
    pass


class NFAParser(AutomataParser):
    def __init__(self, input_file: str):
        super().__init__(input_file)
        self.transitions: dict[tuple[State, str], set[State]] = {}
        self.tags.update({
            '@epsilon'
        })

    def parse_transition(self, tokens: list[str]) -> None:
        if len(tokens) != 3:
            raise NFAParserException(f'Invalid transition format. The transition format is from_state to_state symbol.')

        from_state: State = State(parse_token(tokens[0]))
        to_state: State = State(parse_token(tokens[1]))
        symbol: str = parse_token(tokens[2])

        if (from_state, symbol) not in self.transitions:
            self.transitions[(from_state, symbol)] = set()
        self.transitions[(from_state, symbol)].add(to_state)

    def parse(self) -> tuple[NFA, list[str]]:
        states, alphabet, start_state, final_states, input_words = super().parse()
        return NFA(
            states,
            alphabet,
            self.transitions,
            start_state,
            final_states
        ), input_words