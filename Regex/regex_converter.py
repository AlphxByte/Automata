from Regex.regex import *

class RegexConverter:

    @staticmethod
    def to_implicit_notation(regex: Regex) -> None:
        implicit_regex_str: str = regex.regex_str[0]

        for i in range (1, len(regex.regex_str)):
            if (regex.regex_str[i - 1] in regex.alphabet | {')', '*'} and
                regex.regex_str[i] in regex.alphabet | {'('}):
                implicit_regex_str += '.'
            implicit_regex_str += regex.regex_str[i]

        regex.regex_str = implicit_regex_str

    @staticmethod
    def to_postfix_notation(regex: Regex) -> None:

        def priority(symbol: str) -> int:
            if symbol == '*':
                return 3
            elif symbol == '.':
                return 2
            elif symbol == '|':
                return 1
            else:
                raise RegexException(f"Undefined priority for symbol: {symbol}")

        RegexConverter.to_implicit_notation(regex)
        postfix_regex_str: list[str] = []
        stack: list[str] = []

        for symbol in regex.regex_str:
            if symbol in regex.alphabet:
                postfix_regex_str.append(symbol)
            elif symbol == '(':
                stack.append(symbol)
            elif symbol == ')':
                while stack and stack[-1] != '(':
                    postfix_regex_str.append(stack.pop())
                if stack:
                    stack.pop()
            else:
                while (stack and
                       stack[-1] != '(' and
                       priority(stack[-1]) >= priority(symbol)
                ):
                    postfix_regex_str.append(stack.pop())
                stack.append(symbol)

        while stack:
            postfix_regex_str.append(stack.pop())

        regex.regex_str = ''.join(postfix_regex_str)