import os
from sql_formatter.formatter import Formatter

formatter = Formatter()

with open(f"{os.path.dirname(__file__)}/tests/test_sql/test_01.sql", "r") as file:
  sql = file.read()

new_sql = formatter.format(sql)

print()
print("Original SQL:")
print("-"*20)
print(sql)
print()
print()
print("Formatted SQL:")
print("-"*20)
print(new_sql)

