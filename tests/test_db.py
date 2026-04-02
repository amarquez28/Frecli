import pytest
import sqlite3
import datetime as dt
from pathlib import Path
from frecli.db import init_db, log_command, get_commands, load_ignore_list, prune_commands

@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    """Use a temporary database for every test."""
    test_db = tmp_path / "history.db"
    monkeypatch.setattr("frecli.db.DB_PATH", test_db)
    monkeypatch.setattr("frecli.db.IGNORE_LIST", tmp_path / "ignore")
    init_db()
    yield test_db

def test_init_db_creates_table(temp_db):
    """Verify the commands table exists after init."""
    con = sqlite3.connect(temp_db)
    cur = con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='commands'")
    assert cur.fetchone() is not None
    con.close()

def test_log_command(temp_db):
    """Verify a command is logged correctly."""
    log_command("test command")
    con = sqlite3.connect(temp_db)
    cur = con.execute("SELECT * FROM commands WHERE command = 'test command'")
    assert cur.fetchone() is not None
    con.close()

def test_get_commands_returns_frequency(temp_db):
    """Verify get_commands returns commands sorted by frequency."""
    log_command("git status")
    log_command("git status")
    log_command("git status")
    log_command("ls")
    commands = get_commands()
    assert len(commands) == 2
    assert commands[0][0] == "git status"
    assert commands[0][1] == 3
    assert commands[1][0] == "ls"
    assert commands[1][1] == 1

def test_get_commands_respects_limit(temp_db):
    """Verify get_commands limit parameter works."""
    for i in range(5):
        log_command(f"command_{i}")
    commands = get_commands(limit=3)
    assert len(commands) == 3

def test_ignore_list(temp_db):
    """Verify ignored commands are not logged."""
    ignore_file = temp_db.parent / "ignore"
    ignore_file.write_text("test\nexport\n")
    log_command("test command")
    log_command("export SECRET=abc")
    log_command("git status")
    commands = get_commands()
    assert len(commands) == 1
    assert commands[0][0] == "git status"

def test_ignore_list_handles_comments_and_blanks(temp_db):
    """Verify ignore file handles comments and blank lines."""
    ignore_file = temp_db.parent / "ignore"
    ignore_file.write_text("# this is a comment\n\nsource\n")
    log_command("# this is a comment")
    log_command("source ~/.zshrc")
    log_command("git push")
    commands = get_commands()
    assert len(commands) == 2

def test_prune_commands(temp_db):
    """Verify prune removes old commands."""
    # Insert a command with an old timestamp directly
    con = sqlite3.connect(temp_db)
    old_timestamp = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=100)).strftime("%Y-%m-%d %H:%M:%S")
    con.execute("INSERT INTO commands (command, timestamp) VALUES (?, ?)", ("old command", old_timestamp))
    con.commit()
    con.close()
    # Log a fresh command normally
    log_command("new command")
    # Prune anything older than 90 days
    prune_commands(90)
    commands = get_commands()
    assert len(commands) == 1
    assert commands[0][0] == "new command"

def test_prune_keeps_recent_commands(temp_db):
    """Verify prune does not remove recent commands."""
    log_command("recent command")
    prune_commands(90)
    commands = get_commands()
    assert len(commands) == 1
    assert commands[0][0] == "recent command"
