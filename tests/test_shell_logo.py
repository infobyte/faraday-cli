"""Regression test for the shell logo SyntaxWarning."""

import os
import tempfile
import warnings
from pathlib import Path

os.environ.setdefault(
    "FARADAY_CLI_CONFIG",
    str(Path(tempfile.gettempdir()) / "faraday_cli_shell_logo_test.yml"),
)

SHELL = Path(__file__).resolve().parents[1] / "faraday_cli" / "shell" / "shell.py"


def test_shell_module_compiles_without_syntax_warning():
    source = SHELL.read_text(encoding="utf-8")
    with warnings.catch_warnings():
        warnings.simplefilter("error", SyntaxWarning)
        compile(source, str(SHELL), "exec")


def test_shell_logo_text_is_unchanged():
    from faraday_cli.shell import shell

    assert shell.logo.splitlines()[1].startswith("    ______")
    assert r"\__,_/_/" in shell.logo
