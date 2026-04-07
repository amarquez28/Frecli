import subprocess

import questionary
from rich.console import Console
from rich.table import Table

custom_style = questionary.Style(
    [
        ("highlighted", "fg:green bold"),
    ]
)


def build_table(commands):
    table = Table(title="Frecli History")
    table.add_column("Command", highlight=True, no_wrap=True)
    table.add_column("Count", highlight=True, no_wrap=True)
    for command in commands:
        com, count = command
        table.add_row(com, str(count))
    return table


def display_commands(commands):
    console = Console()
    console.print(build_table(commands))


def handle_user_choice(commands):

    choice = questionary.select(
        "Select a command to run:",
        choices=[str(command) for command, count in commands],
        style=custom_style,
    ).ask()

    if choice is not None:
        subprocess.run(["zsh", "-ic", choice])
    else:
        pass
