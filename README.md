# frecli

A passive zsh command frequency tracker. Logs every command you run to a local SQLite database via a zsh `preexec` hook, then lets you query and re-run your most-used commands through an interactive CLI.

## Install

### Homebrew (recommended)

```bash
brew install amarquez28/tap/frecli
```

Then add this to your `~/.zshrc`:

```bash
source $(brew --prefix)/share/frecli_hook.zsh
```

### Manual

```bash
git clone https://github.com/amarquez28/Frecli.git
cd Frecli
./install.sh
source ~/.zshrc
```

**Requirements:** Python 3.11+ and zsh.

## Usage

```bash
# Open the interactive command selector — pick a command and run it
fr

# View your most frequently used commands (default: top 10)
frecli stats

# Prune old entries (default: older than 90 days)
frecli prune
frecli prune --older-than 30
```

### The `fr` command

Type `fr` to open an interactive selector with your most frequently used commands. Use arrow keys to navigate, Enter to run, or Escape to cancel.

## Ignore List

Create a file at `~/.config/frecli/ignore` to exclude commands from being logged. One prefix per line:

```
# Sensitive commands
export
source
ssh
```

Any command that starts with a listed prefix will be skipped.

## How It Works

frecli hooks into your shell via zsh's `preexec` and `precmd` functions. Every command you run is passively logged to a local SQLite database — only successful commands are tracked. No data leaves your machine.

## Storage

- Database: `~/.local/share/frecli/history.db`
- Ignore list: `~/.config/frecli/ignore`

## Tech Stack

- Python 3.11+
- SQLite (stdlib `sqlite3`)
- [Click](https://click.palletsprojects.com/) — CLI framework
- [Rich](https://rich.readthedocs.io/) — terminal table output
- [Questionary](https://questionary.readthedocs.io/) — interactive command selector
- zsh `preexec`/`precmd` hooks — passive command capture

## License

MIT
