from abc import abstractmethod, ABC

from Automata.automata import Automata


class AutomataEmulator(ABC):
    def __init__(self, output_file: str):
        self.output_file = open(output_file, "w")

    def __del__(self):
        self.output_file.close()

    @abstractmethod
    def run_automata(self, automata: Automata, input_words: list[str]) -> None:
        raise NotImplementedError