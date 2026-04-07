import os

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
    choice_file = "/tmp/frecli_choice"
    # Clean up any previous choice
    if os.path.exists(choice_file):
        os.remove(choice_file)
    try:
        question = questionary.select(
            "Select a command to run:",
            choices=[str(command) for command, count in commands],
            style=custom_style,
        )
        # Add Escape key binding to exit the selector
        @question.application.key_bindings.add("escape", eager=True)
        def handle_escape(event):
            event.app.exit(exception=KeyboardInterrupt("escape"))

        choice = question.unsafe_ask()
        with open(choice_file, "w") as f:
            f.write(choice)
    except KeyboardInterrupt:
        pass
