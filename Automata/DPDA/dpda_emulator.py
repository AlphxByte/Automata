from Automata.automata_emulator import *
from Automata.DPDA.dpda import *


class DPDAEmulator(AutomataEmulator):
    def __init__(self, output_file: str):
        super().__init__(output_file)

    def __del__(self):
        super().__del__()

    def run_automata(self, dpda: DPDA, words: list[str]) -> None:
        for word in words:
            # Avoid infinite recursion
            MAX_STEPS: int = max(10000, len(word) * 10000)

            current_state: State = dpda.get_start_state()
            stack: list[str] = ['@bottom_marker']
            i: int = 0
            steps: int = 0
            accept: bool = False

            while True:
                steps += 1
                if steps > MAX_STEPS:
                    break

                if i == len(word) and dpda.in_final_state(current_state):
                    accept = True
                    break

                top_symbol: str = stack[-1]
                transitioned: bool = False

                if i < len(word):
                    new_state: State | None = dpda.transition(
                        current_state,
                        word[i],
                        top_symbol,
                        stack
                    )

                    if new_state is not None:
                        current_state = new_state
                        i += 1
                        transitioned = True

                if transitioned:
                    continue

                new_state: State | None = dpda.transition(current_state, '@epsilon', top_symbol, stack)
                if new_state is not None:
                    current_state = new_state
                    continue

            if accept:
                self.output_file.write("ACCEPT\n")
            else:
                self.output_file.write("REJECT\n")