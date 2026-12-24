from importlib.metadata import PackageNotFoundError, version

import typer

app = typer.Typer(help="Third Umpire: a cricket stats analyst agent.", no_args_is_help=True)


def get_version() -> str:
    try:
        return version("third-umpire")
    except PackageNotFoundError:
        return "unknown"


@app.callback()
def _root() -> None:
    """Keeps `hello` a real subcommand while it is the only one."""


@app.command()
def hello() -> None:
    """Print the version."""
    typer.echo(get_version())


def main() -> None:
    app()
