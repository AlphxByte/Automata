from Automata.automata import *
from Automata.state import *

class NPDAException(Exception):
    pass

class NPDA(Automata):
    def __init__(
            self,
            states: set[State],
            input_alphabet: set[str],
            stack_alphabet: set[str],
            transitions: dict[tuple[State, str, str], set[tuple[State, tuple[str, ...]]]],
            start_state: State,
            final_states: set[State]
    ):
        super().__init__(states, input_alphabet, start_state, final_states)
        self.transitions: dict[tuple[State, str, str], set[tuple[State, tuple[str, ...]]]] = transitions
        self.input_alphabet: set[str] = input_alphabet | {'@epsilon'}
        self.stack_alphabet: set[str] = stack_alphabet | {'@epsilon', '@bottom_marker'}

        for start_state, input_symbol, stack_symbol in self.transitions:
            if start_state not in self.states:
                raise NPDAException(f"Invalid start_state: {start_state}.")
            if input_symbol not in self.input_alphabet:
                raise NPDAException(f"Invalid input_symbol: {input_symbol}.")
            if stack_symbol not in self.stack_alphabet:
                raise NPDAException(f"Invalid stack_symbol: {stack_symbol}.")

            for new_state, symbols in self.transitions[
                (start_state, input_symbol, stack_symbol)
            ]:
                if new_state not in self.states:
                    raise NPDAException(f"Invalid new_state: {new_state}.")

                for symbol in symbols:
                    if symbol not in self.stack_alphabet:
                        raise NPDAException(f"Invalid stack symbol: {symbol}.")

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
    ) -> list[tuple[State, list[str]]]:
        if not stack:
            raise NPDAException(f"Stack is empty.")
        if state not in self.states:
            raise NPDAException(f"Invalid state: {state}.")
        if input_symbol not in self.input_alphabet:
            raise NPDAException(f"Invalid input_symbol: {input_symbol}.")
        if pop_symbol not in self.stack_alphabet:
            raise NPDAException(f"Invalid pop_symbol: {pop_symbol}.")

        if stack[-1] != pop_symbol:
            return []
        if (state, input_symbol, pop_symbol) not in self.transitions:
            return []

        result: list[tuple[State, list[str]]] = []
        for new_state, push_symbols in self.transitions[(state, input_symbol, pop_symbol)]:
            new_stack = stack.copy()
            new_stack.pop()

            if push_symbols == [] or push_symbols == ['@epsilon']:
                result.append((new_state, new_stack))
                continue

            for symbol in reversed(push_symbols):
                if symbol != '@epsilon':
                    new_stack.append(symbol)

            result.append((new_state, new_stack))

        return result