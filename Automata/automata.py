from Automata.state import *

class InvalidAutomataException(Exception):
    pass

class Automata:
    def __init__(
            self,
            states: set[State],
            alphabet: set[str],
            start_state: State,
            final_states: set[State]
    ):
        self.states: set[State] = states
        self.alphabet: set[str] = alphabet
        self.start_state: State = start_state
        self.final_states: set[State] = final_states

        if start_state not in self.states:
            raise InvalidAutomataException("Invalid start state.")
        for state in self.final_states:
            if state not in self.states:
                raise InvalidAutomataException("Invalid final state.")

    def get_states(self) -> set[State]:
        return self.states

    def get_start_state(self) -> State:
        return self.start_state

    def get_final_states(self) -> set[State]:
        return self.final_states

    def in_final_state(self, state: State) -> bool:
        return state in self.final_states
