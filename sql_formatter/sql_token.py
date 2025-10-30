"""
Token
"""
from enum import Enum

class TokenType(Enum):
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER" 
    STRING = "STRING"
    NUMBER = "NUMBER"
    OPERATOR = "OPERATOR"
    PUNCTUATION = "PUNCTUATION"
    WHITESPACE = "WHITESPACE"
    COMMENT = "COMMENT"
    INLINECOMMENT = "INLINECOMMENT"
    UNKNOWN = "UNKNOWN"


class Token:
    def __init__(self, type: TokenType, value: str, pos: int = 0):
        self.type = type
        self.value = value
        self.pos = pos

    def __str__(self):
        return fr"Token({self.type.name},{repr(self.value)},{self.pos})"


regex_patterns = {
    TokenType.COMMENT: r"(--|#).+\n|/\*.+\*/\n",
    TokenType.INLINECOMMENT: r"/\*.+\*/",
    TokenType.IDENTIFIER: r"[a-zA-Z_][a-zA-Z0-9_]*",
    TokenType.STRING: r"'([^'\\]|\\.)*'|\"([^\"\\]|\\.)*\"",
    TokenType.NUMBER: r"\d+|\d+\.\d+",
    TokenType.OPERATOR: r"[=<>+\-*/]|<=|>=|!=|<>",
    TokenType.PUNCTUATION: r"[(),;.]",
    TokenType.WHITESPACE: r"\s+"
}
