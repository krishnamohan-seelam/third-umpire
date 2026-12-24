from importlib.metadata import PackageNotFoundError, version

import third_umpire
from typer.testing import CliRunner

runner = CliRunner()


def test_hello_prints_bare_version():
    result = runner.invoke(third_umpire.app, ["hello"])

    assert result.exit_code == 0
    assert result.output.strip() == version("third-umpire")


def test_hello_prints_unknown_when_package_not_installed(monkeypatch):
    def raise_not_found(name: str) -> str:
        raise PackageNotFoundError(name)

    monkeypatch.setattr(third_umpire, "version", raise_not_found)

    result = runner.invoke(third_umpire.app, ["hello"])

    assert result.exit_code == 0
    assert result.output.strip() == "unknown"


def test_no_args_shows_help_and_lists_hello():
    result = runner.invoke(third_umpire.app, [])

    assert result.exit_code != 0
    assert "hello" in result.output


def test_unknown_command_fails():
    result = runner.invoke(third_umpire.app, ["nope"])

    assert result.exit_code != 0
