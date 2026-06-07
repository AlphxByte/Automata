import string

def strip_whitespace(token: str) -> str:
    for whitespace in string.whitespace:
        token = token.strip(whitespace)
    return token

def parse_token(token: str) -> str:
    return strip_whitespace(token).strip(',').strip(':')