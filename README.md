# frecli

A passive zsh command frequency tracker. Logs every command you run to a local SQLite database via a zsh `preexec` hook, then lets you query your most-used commands through a clean CLI.

## Install

```bash
git clone https://github.com/yourusername/frecli.git
cd frecli
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Setup

Add this line to your `~/.zshrc` to enable automatic command logging:

```bash
source /path/to/frecli/scripts/hook.zsh
```

Then reload your shell:

```bash
source ~/.zshrc
```

## Usage

```bash
# View your most frequently used commands (default: top 10)
frecli stats

# Manually log a command
frecli log "git status"

# Prune old entries (default: older than 90 days)
frecli prune
frecli prune --older-than 30
```

## Ignore List

Create a file at `~/.config/frecli/ignore` to exclude commands from being logged. One prefix per line:

```
# Sensitive commands
export
source
ssh
```

Any command that starts with a listed prefix will be skipped.

## Storage

- Database: `~/.local/share/frecli/history.db`
- Ignore list: `~/.config/frecli/ignore`

## Tech Stack

- Python 3.11+
- SQLite (stdlib `sqlite3`)
- [Click](https://click.palletsprojects.com/) — CLI framework
- [Rich](https://rich.readthedocs.io/) — terminal table output
- zsh `preexec` hook — passive command capture

## License

MIT
