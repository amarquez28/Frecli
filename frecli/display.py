from rich.console import Console
from rich.table import Table

def build_table(commands):
    table = Table(title="Frecli History")
    table.add_column("Command", highlight=True,no_wrap=True)
    table.add_column("Count", highlight=True,no_wrap=True)
    for command in commands:
        com, count = command
        table.add_row(com, str(count))
    return table
    
def display_commands(commands):
    console = Console()
    console.print(build_table(commands))
