"""
Tokenizer
"""
import re
from sql_formatter.sql_token import Token, TokenType, regex_patterns
from sql_formatter.sql_keywords import keywords


class Tokenizer:
  def __init__(self):
    self.re_patterns = [(t, re.compile(p)) for t, p in regex_patterns.items()]
    self.keywords = keywords

  def tokenize(self, sql: str) -> list[Token]:
    tokens = []
    pos = 0

    while pos < len(sql):
      token_match = False

      for type, re_pattern in self.re_patterns:
        match = re_pattern.match(sql, pos)

        if match:
          value = match.group(0)

          if type == TokenType.IDENTIFIER and value.upper() in self.keywords:
            type = TokenType.KEYWORD

          if type != TokenType.WHITESPACE:
            tokens.append(Token(type, value, pos))
          
          pos = match.end()
          token_match = True
          
          break

      if not token_match:
        tokens.append(Token(TokenType.UNKNOWN, sql[pos], pos))
        pos += 1

    return tokens
