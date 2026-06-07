from CFG.cfg import *
from CFG.cfg_parser_helpers import *
from CFG.cfg_settings import *
from CFG.variable import *

from collections.abc import Callable


class CFGParserException(Exception):
    pass

class CFGParser:
    def __init__(self, input_file_path: str):
        self.input_file = open(input_file_path, "r")

        self.variables: set[Variable] = set()
        self.terminals: set[str] = set()
        self.start_variable: Variable = Variable()
        self.rules: dict[Variable, list[list[Variable | str]]] = {}

        self.tests: list[str] = []
        self.settings: CFGSettings = CFGSettings()

        self.section_parsers: dict[str, Callable[[list[str]], None]] = {
            '@variables': self.parse_variable,
            '@terminals': self.parse_terminal,
            '@rules': self.parse_rule,
            '@start_variable': self.parse_start_variable,
            '@tests': self.parse_test,
            '@settings': self.parse_setting
        }
        self.cfg_special_symbols: set[str] = {
            '@empty_string',
            '@epsilon'
        }
        self.cfg_settings: set[str] = {
            'max_word_length',
            'min_word_length',
            'max_depth',
            'max_words',
            'max_variable_expansions_per_word',
            'generator'
        }

    def __del__(self):
        self.input_file.close()

    def is_cfg_section(self, token: str) -> bool:
        return token in self.section_parsers.keys()

    def is_cfg_special_symbol(self, token: str) -> bool:
        return token in self.cfg_special_symbols

    def is_cfg_setting(self, token: str) -> bool:
        return token in self.cfg_settings

    def parse_variable(self, tokens: list[str]) -> None:
        for token in tokens:
            self.variables.add(Variable(parse_token(token)))

    def parse_terminal(self, tokens: list[str]) -> None:
        for token in tokens:
            self.terminals.add(parse_token(token))

    def parse_rule(self, tokens: list[str]) -> None:
        if len(tokens) < 3:
            raise CFGParserException(f"Invalid rule format. The rule format is variable -> str.")

        variable: Variable = Variable(parse_token(tokens[0]))
        if parse_token(tokens[1]) != '->':
            raise CFGParserException(f'Expected "->", got "{tokens[1]}".')

        rule: list[Variable | str] = []
        for token in tokens[2:]:
            token = parse_token(token)

            if Variable(token) in self.variables:
                rule.append(Variable(token))
            elif token in self.terminals or self.is_cfg_special_symbol(token):
                rule.append(token)
            else:
                raise CFGParserException(f'Invalid token: {token}.')

        if variable not in self.rules:
            self.rules[variable] = []
        self.rules[variable].append(rule)

    def parse_start_variable(self, tokens: list[str]) -> None:
        if len(tokens) != 1:
            raise CFGParserException(f'Multiple start variables are not allowed.')
        if self.start_variable.name != '':
            raise CFGParserException(f'Multiple start variables are not allowed.')

        self.start_variable = Variable(parse_token(tokens[0]))

    def parse_test(self, tokens: list[str]) -> None:
        if len(tokens) != 1:
            raise CFGParserException(f'Multiple tests are not allowed on the same line.')

        if tokens[0] == "@empty_string":
            self.tests.append('')
        else:
            self.tests.append(tokens[0])

    def parse_setting(self, tokens: list[str]) -> None:
        if len(tokens) != 3:
            raise CFGParserException(f'Invalid setting format. The format is setting = value.')

        setting: str = parse_token(tokens[0])
        equal_sign: str = parse_token(tokens[1])
        value: str = parse_token(tokens[2])
        if not self.is_cfg_setting(setting):
            raise CFGParserException(f'Invalid setting: {setting}.')
        if equal_sign != '=':
            raise CFGParserException(f'Expected "=", got "{equal_sign}".')

        self.settings.set_setting(setting, value)

    def parse(self) -> tuple[CFG, CFGSettings, list[str]]:
        current_section: str = ''
        for line in self.input_file:
            tokens: list[str] = strip_whitespace(line).split()
            if not tokens:
                continue

            first_token: str = parse_token(tokens[0])
            if self.is_cfg_section(first_token):
                if len(tokens) == 1:
                    current_section = first_token
                    continue
                else:
                    raise CFGParserException(f'Unexpected symbols after section: {first_token}.')

            try:
                self.section_parsers[current_section](tokens)
            except KeyError:
                raise CFGParserException(f"Invalid section: {tokens}.")

        return CFG(
            self.variables,
            self.terminals,
            self.rules,
            self.start_variable
        ), self.settings, self.tests