import click
from frecli.db import init_db, log_command, get_commands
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
    print(get_commands())
