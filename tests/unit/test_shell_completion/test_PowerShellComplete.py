from click.core import Command
from click.shell_completion import CompletionItem
from click.shell_completion import PowerShellComplete


def test_powershell_format_completion_escapes_help():
    pc = PowerShellComplete(Command("x"), {}, "x", "_X_COMPLETE")
    # Newlines (LF and CRLF) collapse to spaces so the help text stays
    # on a single line and doesn't break the 3-lines-per-item framing
    # consumed by the PowerShell completion script.
    item = CompletionItem("--at", help="first\nsecond\r\nthird")
    assert pc.format_completion(item) == "plain\n--at\nfirst second  third"
    # Items without help text use the "_" sentinel, matching the format
    # produced by ZshComplete.
    item = CompletionItem("--at")
    assert pc.format_completion(item) == "plain\n--at\n_"


def test_powershell_completion_keeps_backslashes(monkeypatch):
    pc = PowerShellComplete(Command("cli"), {}, "cli", "_CLI_COMPLETE")
    monkeypatch.setenv("COMP_WORDS", r"cli --path C:\Users\ann\doc")
    monkeypatch.setenv("COMP_CWORD", "2")
    args, incomplete = pc.get_completion_args()
    assert args == ["--path"]
    assert incomplete == r"C:\Users\ann\doc"


def test_powershell_source_quotes_prog_name():
    pc = PowerShellComplete(Command("x"), {}, "my cli", "_X_COMPLETE")
    source = pc.source()
    assert "-CommandName 'my cli'" in source
    assert "& 'my cli'" in source

    pc = PowerShellComplete(Command("x"), {}, "my'cli", "_X_COMPLETE")
    assert "-CommandName 'my''cli'" in pc.source()
