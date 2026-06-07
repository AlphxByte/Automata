from Automata.automata import *

from Automata.state import *

class NFAException(Exception):
    pass

class NFA(Automata):
    def __init__(
            self,
            states: set[State],
            alphabet: set[str],
            transitions: dict[tuple[State, str], set[State]],
            start_state: State,
            final_states: set[State],
    ):
        super().__init__(states, alphabet, start_state, final_states)
        self.transitions: dict[tuple[State, str], set[State]] = transitions
        self.alphabet = alphabet | {'@epsilon'}

        for start_state, symbol in transitions:
            if start_state not in self.states:
                raise NFAException(f"Invalid start state: {start_state}.")
            if symbol not in self.alphabet and symbol:
                raise NFAException(f"Invalid symbol: {symbol}.")

            for state in transitions[(start_state, symbol)]:
                if state not in self.states:
                    raise NFAException(f"Invalid state: {state}.")

    def epsilon_closure(self, states: set[State]):
        closure: set[State] = set(states)
        stack: list[State] = list(states)

        while stack:
            current_state: State = stack.pop()

            for state in self.transition(current_state, '@epsilon'):
                if state not in closure:
                    closure.add(state)
                    stack.append(state)

        return closure

    def symbol_closure(self, states: set[State], symbol: str) -> set[State]:
        closure: set[State] = set()

        for state in states:
            closure |= self.transition(state, symbol)

        return closure

    def transition(self, state: State, symbol: str) -> set[State]:
        if state not in self.states:
            raise NFAException(f"Invalid state: {state}.")
        if symbol not in self.alphabet:
            raise NFAException(f"Invalid symbol: {symbol}.")

        if (state, symbol) in self.transitions:
            return self.transitions[(state, symbol)]
        else:
            return set()


class NFAFragment:
    state_id: int = 0

    def __init__(
            self,
            transitions: dict[tuple[State, str], set[State]],
            start_state: State,
            final_state: State
    ):
        self.transitions: dict[tuple[State, str], set[State]] = transitions
        self.start_state: State = start_state
        self.final_state: State = final_state

    @staticmethod
    def create_state() -> State:
        NFAFragment.state_id += 1
        return State("q" + str(NFAFragment.state_id - 1))

    @staticmethod
    def add_transition(a: "NFAFragment", from_state: State, to_state: State, symbol: str) -> None:
        if (from_state, symbol) not in a.transitions:
            a.transitions[(from_state, symbol)] = set()
        a.transitions[(from_state, symbol)].add(to_state)

    @staticmethod
    def merge_transitions(
        a: dict[tuple[State, str], set[State]],
        b: dict[tuple[State, str], set[State]]
    ) -> dict[tuple[State, str], set[State]]:
        result: dict[tuple[State, str], set[State]] = {}

        for key, value in a.items():
            result[key] = set(value)

        for key, value in b.items():
            if key not in result:
                result[key] = set(value)
            else:
                result[key] |= value

        return result

    @staticmethod
    def concat(a: "NFAFragment", b: "NFAFragment") -> "NFAFragment":
        transitions: dict[tuple[State, str], set[State]] = NFAFragment.merge_transitions(a.transitions, b.transitions)
        c: NFAFragment = NFAFragment(transitions, a.start_state, b.final_state)

        NFAFragment.add_transition(c, a.final_state, b.start_state, '@epsilon')
        return c

    @staticmethod
    def union(a: "NFAFragment", b: "NFAFragment") -> "NFAFragment":
        new_start_state: State = NFAFragment.create_state()
        new_final_state: State = NFAFragment.create_state()
        transitions: dict[tuple[State, str], set[State]] = NFAFragment.merge_transitions(a.transitions, b.transitions)
        c: NFAFragment = NFAFragment(transitions, new_start_state, new_final_state)

        NFAFragment.add_transition(c, new_start_state, a.start_state, '@epsilon')
        NFAFragment.add_transition(c, new_start_state, b.start_state, '@epsilon')
        NFAFragment.add_transition(c, a.final_state, new_final_state, '@epsilon')
        NFAFragment.add_transition(c, b.final_state, new_final_state, '@epsilon')

        return c

    @staticmethod
    def star(a: "NFAFragment") -> "NFAFragment":
        new_start_state: State = NFAFragment.create_state()
        new_final_state: State = NFAFragment.create_state()
        b: NFAFragment = NFAFragment(
            NFAFragment.merge_transitions(a.transitions, {}),
            new_start_state,
            new_final_state
        )

        NFAFragment.add_transition(b, new_start_state, a.start_state, '@epsilon')
        NFAFragment.add_transition(b, new_start_state, new_final_state, '@epsilon')
        NFAFragment.add_transition(b, a.final_state, a.start_state, '@epsilon')
        NFAFragment.add_transition(b, a.final_state, new_final_state, '@epsilon')

        return b