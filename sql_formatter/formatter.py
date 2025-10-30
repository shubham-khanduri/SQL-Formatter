"""
Formatter
"""
import re
from sql_formatter.tokenizer import Tokenizer
from sql_formatter.sql_token import TokenType, Token
from sql_formatter.sql_keywords import * #keywords, clause_keywords


class Formatter:
  def __init__(self):
    self.tokenizer = Tokenizer()
    self.keywords = keywords

    # temp
    self.indent = " " * 7
    self._tokens = None

    # state
    self.state = {
      "current_clause": None,
      "current_indent": 0,
      "subquery_level": 0
    }


  def format(self, sql: str) -> str:
    tokens = self.tokenizer.tokenize(sql)
    self._tokens = tokens

    formatted_chunks = []
    
    for i in range(len(tokens)):
      token = tokens[i]
      #print(token)

      if token.type == TokenType.COMMENT:
        formatted = token.value
      elif token.type == TokenType.INLINECOMMENT:
        formatted = f" {token.value} "
      elif token.type == TokenType.OPERATOR:
        formatted = f" {token.value} "
      elif token.type == TokenType.PUNCTUATION:
        formatted = self._format_punctuation(token.value, i)
      elif token.type == TokenType.KEYWORD:
        formatted = self._format_keyword(token.value, i)
      else:
        formatted = self._format_default(token.value, i)

      #print(formatted)
      formatted_chunks.append(formatted)
    
    formatted_chunks.append('\n')
    #print(formatted_chunks)
    formatted_sql = "".join(formatted_chunks)

    formatted_sql = self.formatting_cleanup(formatted_sql)

    return formatted_sql

  
  def _format_punctuation(self, value: str, index: int) -> str:
    if value == ',':
      formatted = f",\n{self.indent}"
    elif value == '(':
      formatted = " ("
    elif value == ')':
      formatted = ") "
    elif value == ';':
      formatted = ";\n\n"
    else:
      formatted = value

    return formatted


  def _format_keyword(self, value: str, index: int) -> str:
    keyword = value.upper()

    if keyword in clause_keywords or keyword in join_keywords:
      prev_token = self._get_prev_token(index)

      if keyword == "JOIN" and prev_token.value.upper() in join_keywords:
        formatted = f"{value} "
      else:
        keyword_indent = " " * (6 - len(value))
        formatted = f"\n{keyword_indent}{value} "

    elif keyword in case_keywords:
      if keyword == "CASE":
        formatted = f"{value}"
      elif keyword == "WHEN":
        formatted = f"\n{self.indent}  {value} "
      elif keyword == "THEN":
        formatted = f"{value}\n{self.indent}    "
      elif keyword == "ELSE":
        formatted = f"\n{self.indent}  {value}\n{self.indent}    "
      elif keyword == "END":
        formatted = f"\n{self.indent}{value} "

    elif keyword in logical_keywords:
      if keyword == "AND":
        formatted = f"\n   {value} "
      elif keyword == "OR":
        formatted = f"\n    {value} "

    else:
      formatted = f"{value} "
    
    return formatted
  

  def _format_default(self, value: str, index: int) -> str:
    next_token = self._get_next_token(index)

    if next_token and next_token.type in (TokenType.IDENTIFIER, TokenType.KEYWORD):
      return f"{value} "
    
    return value


  def _get_prev_token(self, index: int) -> Token | None:
    if index == 0:
      return None
    
    return self._tokens[index - 1]
  

  def _get_next_token(self, index: int) -> Token | None:
    if index == len(self._tokens) - 1:
      return None
    
    return self._tokens[index + 1]
  
  def formatting_cleanup(self, sql: str) -> str:
    formatted = re.sub(r' +\n', '\n', sql)
    #formatted = re.sub(r'\n\s*\n', '\n', formatted)
    formatted = formatted.strip()
    formatted += '\n'

    return formatted
  
  
      
