from Automata.automata_emulator import *
from Automata.NFA.nfa import *


class NFAEmulator(AutomataEmulator):
    def __init__(self, output_file: str):
        super().__init__(output_file)

    def __del__(self):
        super().__del__()

    def run_automata(self, nfa: NFA, input_words: list[str]) -> None:
        for word in input_words:
            active_states: set[State] = set()
            active_states.add(nfa.get_start_state())
            active_states |= nfa.epsilon_closure(active_states)

            for character in word:
                new_active_states: set[State] = set()

                for state in active_states:
                    new_active_states |= nfa.transition(state, character)

                active_states = nfa.epsilon_closure(new_active_states)

            accepted: bool = False
            for state in active_states:
                if nfa.in_final_state(state):
                    self.output_file.write("ACCEPT\n")
                    accepted = True
                    break

            if not accepted:
                self.output_file.write("REJECT\n")