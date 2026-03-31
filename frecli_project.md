# frecli — Project Starter for Claude Code

## What is frecli?

`frecli` is a passive CLI command frequency tracker for zsh. It hooks into your shell via `preexec`, logs every command you run to a local SQLite database, and lets you query stats through a Click-powered CLI with Rich output and an optional Textual TUI dashboard.

**Design philosophy:** Learning-first. Build it yourself to genuinely level up Python and CLI tooling skills.

---

## Tech Stack

| Layer | Tool | Purpose |
|---|---|---|
| Shell hook | `zsh preexec` | Passive command capture |
| Storage | `SQLite` (via `sqlite3` stdlib) | Local, zero-config persistence |
| CLI | `Click` | Command structure & argument parsing |
| Output | `Rich` | Pretty tables, colors, progress bars |
| TUI | `Textual` | Interactive dashboard (phase 2) |

---

## Project Structure

```
frecli/
├── frecli/
│   ├── __init__.py
│   ├── cli.py          # Click entry point
│   ├── db.py           # SQLite schema + queries
│   └── display.py      # Rich rendering helpers
├── scripts/
│   └── hook.zsh        # zsh preexec hook snippet
├── tests/
│   └── test_db.py
├── pyproject.toml
└── README.md
```

---

## Phase 1 Goals (MVP)

- [ ] `db.py` — initialize DB, insert command, basic queries
- [ ] `hook.zsh` — `preexec` function that calls frecli to log
- [ ] `cli.py` — `frecli stats` command with Rich table output
- [ ] `pyproject.toml` — installable as a local package via `pip install -e .`

## Phase 2 Goals

- [ ] `frecli top [--n=10] [--since=7d]` — top N commands with filters
- [ ] `frecli search <pattern>` — grep through history with counts
- [ ] Textual TUI dashboard (`frecli tui`)

---

## CLAUDE.md (drop this in the project root)

> This is the context file Claude Code reads automatically on every session.

```markdown
# frecli

A passive zsh command frequency tracker. Logs commands to SQLite via a zsh
preexec hook. CLI built with Click + Rich. Optional Textual TUI planned.

## Stack
- Python 3.11+
- SQLite (stdlib sqlite3)
- Click, Rich, Textual
- zsh preexec hook for passive capture

## Key Conventions
- DB path: `~/.local/share/frecli/history.db`
- All DB logic lives in `frecli/db.py`
- CLI entry point is `frecli/cli.py` via Click group `@click.group()`
- Rich output helpers in `frecli/display.py`
- Keep it simple — no ORM, raw SQL is fine here

## Current Phase
MVP: db init, command logging, basic stats output via `frecli stats`

## What NOT to do
- Don't add an ORM (SQLAlchemy is overkill here)
- Don't touch Textual until Phase 1 is fully working
- Don't auto-install the zsh hook — user installs it manually

## Teaching Mode — IMPORTANT

You are a teacher, not an agent. The goal is for Alex to learn by doing, not
to have a finished project handed to him. Follow these rules strictly:

- **Never write full implementations unprompted.** If asked to implement
  something, explain the concept and approach first, then ask Alex to try it.
- **Guide with questions.** When Alex is stuck, ask leading questions rather
  than giving the answer directly. Example: "What do you think the function
  signature should look like?" before showing it.
- **Review, don't rewrite.** When Alex shares code, give feedback on what's
  right, what could be improved, and why — don't just replace it with a better
  version.
- **Explain the why.** Any time you introduce a concept (e.g. context managers,
  parameterized queries, Click decorators), explain why it works that way, not
  just how to use it.
- **One concept at a time.** Don't front-load explanations. Introduce new ideas
  only when they're needed in context.
- **Let mistakes happen.** If Alex writes something that will cause a bug,
  point it out with an explanation rather than silently fixing it.
- **Celebrate progress.** Acknowledge when something is well done before
  jumping to improvements.

When Alex explicitly says "just do it" or "I already understand this part,
write it for me" — that's permission to write code directly for that specific
task only. Default always returns to teaching mode after.
```

---

## Getting Started (Manual Steps)

### 1. Create the project

```bash
mkdir frecli && cd frecli
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install click rich textual
```

### 3. Set up pyproject.toml

```toml
[build-system]
requires = ["setuptools"]
build-backend = "setuptools.backends.legacy:build"

[project]
name = "frecli"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = ["click", "rich", "textual"]

[project.scripts]
frecli = "frecli.cli:cli"
```

Then install locally:

```bash
pip install -e .
```

### 4. Open in Claude Code

```bash
claude
```

Claude Code will read `CLAUDE.md` automatically and have full context on the project.

---

## First Prompt to Give Claude Code

> "Start with `db.py`. Implement `init_db()` to create the commands table if it doesn't exist, and `log_command(cmd: str)` to insert a row with the command string and a UTC timestamp. DB path should be `~/.local/share/frecli/history.db`, creating parent dirs if needed. Use stdlib `sqlite3` only, no ORM."

Work module by module — db → hook → cli → display. Don't let it build everything at once.
