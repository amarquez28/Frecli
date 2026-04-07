import click
from frecli.db import init_db, log_command, get_commands, prune_commands
from frecli.display import display_commands, handle_user_choice

@click.group()
def cli():
    init_db()
    pass
    
@cli.command()
@click.argument('cmd')
def log(cmd: str):
    log_command(cmd)
    
@cli.command()
def stats():
    display_commands(get_commands())
    
@cli.command()
@click.option('--older-than', type=int, default=90)
def prune(older_than: int):
    prune_commands(older_than)

@cli.command()
def run():
    handle_user_choice(get_commands())
     