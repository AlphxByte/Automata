from CFG.cfg_settings import *
from CFG.variable import *

import random
from queue import Queue


class CFGException(Exception):
    pass

class CFG:
    def __init__(
            self,
            variables: set[Variable],
            terminals: set[str],
            rules: dict[Variable, list[list[Variable | str]]],
            start_variable: Variable
    ):
        self.variables: set[Variable] = variables
        self.terminals: set[str] = terminals
        self.rules: dict[Variable, list[list[Variable | str]]] = rules
        self.start_variable: Variable = start_variable

        for variable in self.variables:
            if str(variable) in self.terminals:
                raise CFGException(f"Symbol {variable} cannot be a variable and a terminal.")
            if variable not in self.rules:
                raise CFGException(f"Variable {variable} doesn't have a derivations.")

        if start_variable not in self.variables:
            raise CFGException(f"Invalid start variable: {start_variable}.")
        for variable in self.rules:
            if variable not in self.variables:
                raise CFGException(f"Invalid variable: {variable}.")

            for rule in self.rules[variable]:
                if '@epsilon' in rule and len(rule) != 1:
                    raise CFGException(f"Symbol @epsilon found in rule with size not 1: {rule}.")
                if len(rule) == 0:
                    raise CFGException(f"Rule cannot be empty.")

                for symbol in rule:
                    if not self.valid_symbol(symbol):
                        raise CFGException(f"Invalid symbol: {symbol}.")

    def valid_symbol(self, symbol: Variable | str) -> bool:
        return (
            symbol in self.variables
            or symbol in self.terminals
            or symbol == '@epsilon'
        )

    def get_variables(self) -> set[Variable]:
        return self.variables

    def get_terminals(self) -> set[str]:
        return self.terminals

    def get_rules(self) -> dict[Variable, list[list[Variable | str]]]:
        return self.rules

    def get_start_variable(self) -> Variable:
        return self.start_variable

    def generate_words(self, cfg_settings: CFGSettings) -> list[str]:

        def leftmost_variable_index(sentence: list[Variable | str]) -> int:
            for i, symbol in enumerate(sentence):
                if isinstance(symbol, Variable):
                    return i

            raise CFGException("No variable found.")

        def get_terminals_count(sentence: list[Variable | str]) -> int:
            count: int = 0
            for symbol in sentence:
                if isinstance(symbol, str) and symbol != '@epsilon':
                    count += 1

            return count

        words_generated: set[str] = set()
        if cfg_settings.generator == CFGGenerator.BFS:
            queue: Queue[tuple[list[Variable | str], int, dict[Variable, int]]] = Queue()
            queue.put(([self.start_variable], 0, {}))

            while not queue.empty():
                sentence, depth, expansions = queue.get()
                terminals_count: int = get_terminals_count(sentence)

                if len(words_generated) >= cfg_settings.max_words:
                    break
                if depth > cfg_settings.max_depth:
                    continue
                if terminals_count > cfg_settings.max_word_length:
                    continue

                if terminals_count == len(sentence):
                    word: str = ''.join([symbol if symbol != '@epsilon' else '' for symbol in sentence])
                    if cfg_settings.min_word_length <= len(word) <= cfg_settings.max_word_length:
                        if not len(word):
                            word = '@epsilon'

                        words_generated.add(word)
                        continue

                variable_index: int = leftmost_variable_index(sentence)
                variable: Variable = sentence[variable_index]
                if (variable in expansions
                    and expansions[variable] >= cfg_settings.max_variable_expansions_per_word
                ):
                    continue

                for rule in self.rules[variable]:
                    replacement: list[Variable | str] = rule
                    if rule == ['@epsilon']:
                        replacement = []

                    new_sentence: list[Variable | str] = (
                            sentence[:variable_index]
                            + replacement
                            + sentence[variable_index + 1:]
                    )
                    new_expansions: dict[Variable, int] = expansions.copy()
                    new_expansions[variable] = new_expansions.get(variable, 0) + 1
                    queue.put(
                        (
                            new_sentence,
                            depth + 1,
                            new_expansions
                        )
                    )
        else:
            MAX_STEPS: int = cfg_settings.max_depth * cfg_settings.max_words * 1000
            steps: int = 0

            while len(words_generated) < cfg_settings.max_words:
                sentence: list[Variable | str] = [self.start_variable]
                depth: int = 0
                expansions: dict[Variable, int] = {}

                while True:
                    terminals_count: int = get_terminals_count(sentence)

                    if steps > MAX_STEPS:
                        print('Step limit reached.')
                        return list(words_generated)
                    if depth > cfg_settings.max_depth:
                        break
                    if terminals_count > cfg_settings.max_word_length:
                        break

                    if terminals_count == len(sentence):
                        word: str = ''.join([symbol if symbol != '@epsilon' else '' for symbol in sentence])
                        if cfg_settings.min_word_length <= len(word) <= cfg_settings.max_word_length:
                            if not len(word):
                                word = '@epsilon'

                            words_generated.add(word)
                            break

                    variable_index: int = leftmost_variable_index(sentence)
                    variable: Variable = sentence[variable_index]
                    rule: list[Variable | str] = random.choice(self.rules[variable])
                    replacement: list[Variable | str] = rule
                    if (variable in expansions
                        and expansions[variable] >= cfg_settings.max_variable_expansions_per_word
                    ):
                        break

                    if rule == ['@epsilon']:
                        replacement = []

                    expansions.update({
                        variable: expansions.get(variable, 0) + 1
                    })
                    sentence = (
                            sentence[:variable_index]
                            + replacement
                            + sentence[variable_index + 1:]
                    )
                    depth += 1
                    steps += 1

        return sorted(words_generated)