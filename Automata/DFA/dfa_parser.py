from Automata.DFA.dfa import *

from Automata.state import *

from Automata.automata_parser import AutomataParser
from Automata.automata_parser_helpers import *

class DFAParserException(Exception):
    pass


class DFAParser(AutomataParser):
    def __init__(self, input_file: str):
        super().__init__(input_file)
        self.transitions: dict[tuple[State, str], State] = {}

    def __del__(self):
        super().__del__()

    def parse_transition(self, tokens: list[str]) -> None:
        if len(tokens) != 3:
            raise DFAParserException(f'Invalid transition format. The transition format is from_state to_state symbol.')

        from_state: State = State(parse_token(tokens[0]))
        to_state: State = State(parse_token(tokens[1]))
        symbol: str = parse_token(tokens[2])
        self.transitions[(from_state, symbol)] = to_state

    def parse(self) -> tuple[DFA, list[str]]:
        states, alphabet, start_state, final_states, input_words = super().parse()
        return DFA(
            states,
            alphabet,
            self.transitions,
            start_state,
            final_states
        ), input_words