from Automata.automata import *


class DFAException(Exception):
    pass


class DFA(Automata):
    def __init__(
            self,
            states: set[State],
            alphabet: set[str],
            transitions: dict[tuple[State, str], State],
            start_state: State,
            final_states: set[State]
    ):
        super().__init__(states, alphabet, start_state, final_states)
        self.transitions: dict[tuple[State, str], State] = transitions

        for start_state, symbol in self.transitions:
            if start_state not in self.states:
                raise DFAException(f"Invalid start state: {start_state}.")
            if self.transitions[(start_state, symbol)] not in self.states:
                raise DFAException(f"Invalid state: {self.transitions[(start_state, symbol)]}.")
            if symbol not in self.alphabet:
                raise DFAException(f"Invalid symbol: {symbol}.")

        if len(self.transitions) != len(self.states) * len(self.alphabet):
            raise DFAException("Invalid number of transitions.")

    def transition(self, state: State, symbol: str) -> State:
        if state not in self.states:
            raise DFAException(f"Invalid state: {state}.")
        if symbol not in self.alphabet:
            raise DFAException(f"Invalid symbol: {symbol}.")

        return self.transitions[(state, symbol)]