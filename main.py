from Automata.DFA.dfa_emulator import *
from Automata.DFA.dfa_parser import *

from Automata.NFA.nfa_emulator import *
from Automata.NFA.nfa_parser import *

from Automata.DPDA.dpda_emulator import *
from Automata.DPDA.dpda_parser import *

from Automata.NPDA.npda_emulator import *
from Automata.NPDA.npda_parser import *
from CFG.cfg_parser import CFGParser

from Regex.regex_parser import *
from Regex.regex_converter import *

from Converter.converter import *

import sys

def main() -> int:
    if len(sys.argv) != 4:
        print("Usage: python main.py <type> <input> <output>")
        return 1

    type_entry = sys.argv[1]
    input_file = sys.argv[2]
    output_file = sys.argv[3]

    if type_entry == "dfa":
        parser: DFAParser = DFAParser(input_file)
        dfa, input_words = parser.parse()

        emulator: DFAEmulator = DFAEmulator(output_file)
        emulator.run_automata(dfa, input_words)
    elif type_entry == "nfa":
        parser: NFAParser = NFAParser(input_file)
        nfa, input_words = parser.parse()

        emulator: NFAEmulator = NFAEmulator(output_file)
        emulator.run_automata(nfa, input_words)
    elif type_entry == 'dpda':
        parser: DPDAParser = DPDAParser(input_file)
        dpda, input_words = parser.parse()

        emulator: DPDAEmulator = DPDAEmulator(output_file)
        emulator.run_automata(dpda, input_words)
    elif type_entry == 'npda':
        parser: NPDAParser = NPDAParser(input_file)
        npda, input_words = parser.parse()

        emulator: NPDAEmulator = NPDAEmulator(output_file)
        emulator.run_automata(npda, input_words)
    elif type_entry == 'cfg':
        parser: CFGParser = CFGParser(input_file)
        cfg, cfg_settings, tests = parser.parse()

        words_generated: list[str] = cfg.generate_words(cfg_settings)
        with open(output_file, "w") as file:
            for word in words_generated:
                file.write(word + "\n")
    elif type_entry == "cfg_to_npda":
        parser: CFGParser = CFGParser(input_file)
        cfg, cfg_settings, tests = parser.parse()

        npda: NPDA = Converter.cfg_to_npda(cfg)
        emulator: NPDAEmulator = NPDAEmulator(output_file)
        emulator.run_automata(npda, tests)
    elif type_entry == "regex":
        parser: RegexParser = RegexParser(input_file)
        regex, tests = parser.parse()
        print(regex.regex_str)
        RegexConverter.to_postfix_notation(regex)
        print(regex.regex_str)
    elif type_entry == 'regex_to_nfa':
        parser: RegexParser = RegexParser(input_file)
        regex, tests  = parser.parse()
        RegexConverter.to_postfix_notation(regex)

        nfa: NFA = Converter.regex_to_nfa(regex)
        emulator: NFAEmulator = NFAEmulator(output_file)
        emulator.run_automata(nfa, tests)
    elif type_entry == 'regex_to_dfa':
        parser: RegexParser = RegexParser(input_file)
        regex, tests = parser.parse()
        RegexConverter.to_postfix_notation(regex)

        dfa: DFA = Converter.regex_to_dfa(regex)
        emulator: DFAEmulator = DFAEmulator(output_file)
        emulator.run_automata(dfa, tests)

    return 0

if __name__ == '__main__':
    sys.exit(main())