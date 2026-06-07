from enum import Enum


class CFGSettingsException(Exception):
    pass


class CFGGenerator(Enum):
    BFS = "BFS"
    RANDOM = "RANDOM"


class CFGSettings:
    def __init__(
            self,
            max_word_length: int = 20,
            min_word_length: int = 0,
            max_depth: int = 10,
            max_words: int = 10,
            max_variable_expansions_per_word: int = 10,
            generator: CFGGenerator = CFGGenerator.BFS
    ):
        self.max_word_length: int = max_word_length
        self.min_word_length: int = min_word_length
        self.max_depth: int = max_depth
        self.max_words: int = max_words
        self.max_variable_expansions_per_word: int = max_variable_expansions_per_word
        self.generator: CFGGenerator = generator

        self.validate_settings()

    def validate_settings(self) -> None:
        if self.max_word_length < 0:
            raise CFGSettingsException("max_word_length must be greater or equal than 0.")
        if self.min_word_length < 0:
            raise CFGSettingsException("min_word_length must be greater than 0.")
        if self.max_depth <= 0:
            raise CFGSettingsException("max_depth must be greater or equal than 0.")
        if self.max_variable_expansions_per_word < 0:
            raise CFGSettingsException("max_variable_expansions_per_word must be greater than 0.")
        if self.max_words < 0:
            raise CFGSettingsException("max_words must be greater than 0.")

    def set_setting(self, setting: str, value: str) -> None:
        if setting == 'max_word_length':
            self.max_word_length = int(value)
        elif setting == 'min_word_length':
            self.min_word_length = int(value)
        elif setting == 'max_depth':
            self.max_depth = int(value)
        elif setting == 'max_words':
            self.max_words = int(value)
        elif setting == 'max_variable_expansions_per_word':
            self.max_variable_expansions_per_word = int(value)
        elif setting == 'generator':
            try:
                self.generator = CFGGenerator(value)
            except CFGSettingsException:
                raise CFGSettingsException("Invalid generator specified.")

        self.validate_settings()