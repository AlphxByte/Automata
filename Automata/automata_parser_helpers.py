import string

def strip_whitespaces(token: str) -> str:
    for whitespace in string.whitespace.split():
        token = token.strip(whitespace)
    return token

def parse_token(token: str) -> str:
    return strip_whitespaces(token).strip(',').strip(':')