from queue import Queue

from Automata.DFA.dfa import *
from Automata.NFA.nfa import *
from Automata.NPDA.npda import *

from CFG.cfg import *

from Regex.regex import *

class ConverterException(Exception):
    pass

class Converter:

    @staticmethod
    def regex_to_nfa(regex: Regex) -> NFA:
        stack: list[NFAFragment] = []

        for character in regex.regex_str:
            if regex.is_in_alphabet(character):
                start_state: State = NFAFragment.create_state()
                final_state: State = NFAFragment.create_state()

                transitions: dict[tuple[State, str], set[State]] = {
                    (start_state, character): {final_state}
                }
                stack.append(NFAFragment(transitions, start_state, final_state))
            elif character == '.':
                b: NFAFragment = stack.pop()
                a: NFAFragment = stack.pop()
                stack.append(NFAFragment.concat(a, b))
            elif character == '|':
                b: NFAFragment = stack.pop()
                a: NFAFragment = stack.pop()
                stack.append(NFAFragment.union(a, b))
            elif character == '*':
                a: NFAFragment = stack.pop()
                stack.append(NFAFragment.star(a))
            else:
                raise ConverterException(f'Invalid character found: {character}')

        states: set[State] = {stack[-1].final_state}
        for from_state, symbol in stack[-1].transitions:
            states.add(from_state)
            states |= stack[-1].transitions[(from_state, symbol)]

        nfa: NFA = NFA(
            states,
            regex.alphabet,
            stack[-1].transitions,
            stack[-1].start_state,
            {stack[-1].final_state}
        )
        return nfa

    @staticmethod
    def nfa_to_dfa(nfa: NFA) -> DFA:
        state_id: int = 0

        def create_state() -> State:
            nonlocal state_id
            state_id += 1
            return State("q" + str(state_id - 1))

        start_state_set: set[State] = nfa.epsilon_closure({nfa.start_state})

        start_state: State = create_state()
        states: set[State] = {start_state}
        alphabet: set[str] = nfa.alphabet - {'@epsilon'}
        transitions: dict[tuple[State, str], State] = {}
        final_states: set[State] = set()

        dfa_state_map: dict[frozenset[State], State] = {
            frozenset(start_state_set): start_state
        }

        que: Queue = Queue()
        que.put((start_state, start_state_set))
        while not que.empty():
            state, active_state_set = que.get()

            for symbol in alphabet:
                symbol_closure = nfa.symbol_closure(active_state_set, symbol)
                state_closure = nfa.epsilon_closure(symbol_closure)
                state_set = frozenset(state_closure)
                if not state_set:
                    continue

                if state_set not in dfa_state_map:
                    new_state: State = create_state()
                    states.add(new_state)
                    dfa_state_map[state_set] = new_state
                    que.put((new_state, state_closure))
                else:
                    new_state = dfa_state_map[state_set]

                if state_closure.intersection(nfa.final_states):
                    final_states.add(new_state)

                transitions[(state, symbol)] = new_state

        return DFA(states, alphabet, transitions, start_state, final_states)

    @staticmethod
    def regex_to_dfa(regex: Regex) -> DFA:
        nfa: NFA = Converter.regex_to_nfa(regex)
        dfa: DFA = Converter.nfa_to_dfa(nfa)
        return dfa

    @staticmethod
    def cfg_to_npda(cfg: CFG) -> NPDA:
        start_state: State = State("q_start")
        state: State = State("q")
        final_state: State = State("q_final")

        states: set[State] = {start_state, state, final_state}
        input_alphabet: set[str] = cfg.get_terminals()
        stack_alphabet: set[str] = (
                {'@bottom_marker'}
                | cfg.get_terminals()
                | {variable.name for variable in cfg.get_variables()}
        )
        transitions: dict[tuple[State, str, str], set[tuple[State, tuple[str, ...]]]] = {}
        final_states: set[State] = {final_state}

        transitions[(start_state, '@epsilon', '@epsilon')] = {
            (
                state,
                (cfg.start_variable.name, '@bottom_marker')
            )
        }

        for variable in cfg.get_variables():
            for rule in cfg.rules[variable]:
                input_symbol: str = '@epsilon'
                pop_symbol: str = variable.name
                push_symbols: list[str] = []

                if rule != ['@epsilon']:
                    for symbol in rule:
                        if isinstance(symbol, Variable):
                            push_symbols.append(symbol.name)
                        else:
                            push_symbols.append(symbol)
                else:
                    push_symbols.append('@epsilon')

                if (state, input_symbol, pop_symbol) not in transitions:
                    transitions[(state, input_symbol, pop_symbol)] = set()
                transitions[(state, input_symbol, pop_symbol)].add(
                    (
                        state,
                        tuple(push_symbols)
                    )
                )

        for terminal in cfg.terminals:
            input_symbol: str = terminal
            pop_symbol: str = terminal

            if (state, input_symbol, pop_symbol) not in transitions:
                transitions[(state, input_symbol, pop_symbol)] = set()
            transitions[(state, input_symbol, pop_symbol)].add(
                (
                    state,
                    tuple(['@epsilon'])
                )
            )

        transitions[(state, '@epsilon', '@bottom_marker')] = {
            (
                final_state,
                tuple(['@epsilon'])
            )
        }

        return NPDA(
            states,
            input_alphabet,
            stack_alphabet,
            transitions,
            start_state,
            final_states
        )