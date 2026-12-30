import pytest

from click.shell_completion import _split_arg_string_powershell
from click.shell_completion import split_arg_string


@pytest.mark.parametrize(
    ("value", "expect"),
    [
        ("cli a b c", ["cli", "a", "b", "c"]),
        ("cli 'my file", ["cli", "my file"]),
        ("cli 'my file'", ["cli", "my file"]),
        ("cli my\\", ["cli", "my"]),
        ("cli my\\ file", ["cli", "my file"]),
    ],
)
def test_split_arg_string(value, expect):
    assert split_arg_string(value) == expect


@pytest.mark.parametrize(
    ("value", "expect"),
    [
        ("cli a b c", ["cli", "a", "b", "c"]),
        ("  cli   a  ", ["cli", "a"]),
        ("", []),
        # backslashes are literal in PowerShell, they do not escape
        (r"cli --path C:\Users\ann\doc", ["cli", "--path", "C:\\Users\\ann\\doc"]),
        (r"cli C:\Temp\\", ["cli", "C:\\Temp\\\\"]),
        # single quotes are literal, '' is an escaped quote
        ("cli 'C:\\Program Files\\app'", ["cli", "C:\\Program Files\\app"]),
        ("'it''s' x", ["it's", "x"]),
        # double quotes: backtick escapes, "" is an escaped quote
        ('cli "a b" c', ["cli", "a b", "c"]),
        ('"a""b"', ['a"b']),
        ("a` b", ["a b"]),
        # unterminated quote or escape keeps the partial token
        ("'unclosed", ["unclosed"]),
        ("a`", ["a"]),
    ],
)
def test_split_arg_string_powershell(value, expect):
    assert _split_arg_string_powershell(value) == expect
