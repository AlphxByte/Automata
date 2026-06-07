from Automata.automata import *
from Automata.state import *
from CFG.variable import Variable


class DPDAException(Exception):
    pass

class DPDA(Automata):
    def __init__(
            self,
            states: set[State],
            input_alphabet: set[str],
            stack_alphabet: set[str],
            transitions: dict[tuple[State, str, str], tuple[State, list[str]]],
            start_state: State,
            final_states: set[State]
    ):
        super().__init__(states, input_alphabet, start_state, final_states)
        self.transitions: dict[tuple[State, str, str], tuple[State, list[str]]] = transitions
        self.input_alphabet: set[str] = input_alphabet | {'@epsilon'}
        self.stack_alphabet: set[str] = stack_alphabet | {'@epsilon', '@bottom_marker'}

        for start_state, input_symbol, stack_symbol in self.transitions:
            if start_state not in self.states:
                raise DPDAException(f"Invalid start_state: {start_state}.")
            if input_symbol not in self.input_alphabet:
                raise DPDAException(f"Invalid input_symbol: {input_symbol}.")
            if stack_symbol not in self.stack_alphabet:
                raise DPDAException(f"Invalid stack_symbol: {stack_symbol}.")

            new_state, symbols = self.transitions[(start_state, input_symbol, stack_symbol)]
            if new_state not in self.states:
                raise DPDAException(f"Invalid new_state: {new_state}.")
            for symbol in symbols:
                if symbol not in self.stack_alphabet:
                    raise DPDAException(f"Invalid stack symbol: {symbol}.")

        for state in self.states:
            for stack_symbol in self.stack_alphabet:
                if (state, '@epsilon', stack_symbol) in self.transitions:
                    for symbol in self.input_alphabet:
                        if symbol == '@epsilon':
                            continue

                        if (state, symbol, stack_symbol) in self.transitions:
                            raise DPDAException(f"Illegal transitions: ({state}, '@epsilon', {stack_symbol})\n ({state}, {symbol}, {stack_symbol}).")

    def get_input_alphabet(self) -> set[str]:
        return self.input_alphabet

    def get_stack_alphabet(self) -> set[str]:
        return self.stack_alphabet

    def transition(
            self,
            state: State,
            input_symbol: str,
            pop_symbol: str,
            stack: list[str]
    ) -> State | None:
        if not stack:
            raise DPDAException(f"Stack is empty.")
        if state not in self.states:
            raise DPDAException(f"Invalid state: {state}.")
        if input_symbol not in self.input_alphabet:
            raise DPDAException(f"Invalid input_symbol: {input_symbol}.")
        if pop_symbol not in self.stack_alphabet:
            raise DPDAException(f"Invalid pop_symbol: {pop_symbol}.")

        if stack[-1] != pop_symbol:
            return None
        if (state, input_symbol, pop_symbol) not in self.transitions:
            return None

        new_state, push_symbols = self.transitions[(state, input_symbol, pop_symbol)]
        stack.pop()

        for symbol in reversed(push_symbols):
            if symbol != '@epsilon':
                stack.append(symbol)
        return new_state