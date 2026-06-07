from Automata.automata_emulator import *
from Automata.DFA.dfa import *


class DFAEmulator(AutomataEmulator):
    def __init__(self, output_file: str):
        super().__init__(output_file)

    def __del__(self):
        super().__del__()

    def run_automata(self, dfa: DFA, input_words: list[str]) -> None:
        for word in input_words:
            current_state: State = dfa.get_start_state()
            for character in word:
                current_state = dfa.transition(current_state, character)

            if dfa.in_final_state(current_state):
                self.output_file.write("ACCEPT\n")
            else:
                self.output_file.write("REJECT\n")