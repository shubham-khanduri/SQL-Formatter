import pytest
import os
from sql_formatter.formatter import Formatter


sql_files = os.listdir(f"{os.path.dirname(__file__)}/test_sql")


@pytest.mark.parametrize('sql_file', sql_files)
def test_sql_formatting(sql_file):
  expected_sql_file = f"expected_{sql_file}"

  with open(f"{os.path.dirname(__file__)}/test_sql/{sql_file}") as file:
    original_sql = file.read()

  formatter = Formatter()
  formatted_sql = formatter.format(original_sql)

  with open(f"{os.path.dirname(__file__)}/expected_sql/{expected_sql_file}") as file:
    expected_sql = file.read()

  assert formatted_sql == expected_sql
