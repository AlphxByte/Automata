from Automata.automata_emulator import *
from Automata.NPDA.npda import *

from queue import Queue


class NPDAEmulator(AutomataEmulator):
    def __init__(self, output_file: str):
        super().__init__(output_file)

    def __del__(self):
        super().__del__()

    def run_automata(self, npda: NPDA, words: list[str]) -> None:
        for word in words:
            # Avoid infinite recursion
            MAX_STEPS: int = max(10000, len(word) * 10000)

            steps: int = 0
            accept: bool = False
            visited: set[tuple[State, int, tuple[str, ...]]] = set()

            queue: Queue = Queue()
            queue.put((npda.get_start_state(), 0, ['@bottom_marker']))

            while not queue.empty():
                state, index, stack = queue.get()
                if (state, index, tuple(stack)) in visited:
                    continue
                visited.add((state, index, tuple(stack)))

                steps += 1
                if steps > MAX_STEPS:
                    break

                if index == len(word) and npda.in_final_state(state):
                    accept = True
                    break

                top_symbol = stack[-1]

                for new_state, new_stack in npda.transition(
                    state,
                    '@epsilon',
                    top_symbol,
                    stack
                ):
                    queue.put((new_state, index, list(new_stack)))

                if index < len(word):
                    for new_state, new_stack in npda.transition(
                        state,
                        word[index],
                        top_symbol,
                        stack
                    ):
                        queue.put((new_state, index + 1, new_stack))

            if accept:
                self.output_file.write("ACCEPT\n")
            else:
                self.output_file.write("REJECT\n")