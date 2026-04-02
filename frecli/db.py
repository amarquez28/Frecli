import sqlite3
from pathlib import Path
import datetime as dt


DB_PATH = Path.home() / ".local" / "share" / "frecli" / "history.db"
IGNORE_LIST = Path.home() / ".config" / "frecli" / "ignore"

def init_db():
    try:
        if not DB_PATH.parent.exists():
            DB_PATH.parent.mkdir(parents=True)
        if not IGNORE_LIST.exists():
            IGNORE_LIST.parent.mkdir(parents=True, exist_ok=True)
            IGNORE_LIST.touch()
        with sqlite3.connect(DB_PATH) as con:
            cur = con.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS commands (id INTEGER PRIMARY KEY, command TEXT, timestamp TEXT)")
    except sqlite3.Error as e:
        print(f"Error initializing database: {e}")
        
def load_ignore_list():
    if IGNORE_LIST.exists():
        with open(IGNORE_LIST, "r") as f:
            return set(line.strip() for line in f if line.strip() and not line.startswith('#'))
    return set()

def log_command(cmd: str):
    try:
        prefixes = tuple(load_ignore_list())
        if cmd.startswith(prefixes):
            return
        with sqlite3.connect(DB_PATH) as con:
            cur = con.cursor()
            timestamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
            cur.execute("INSERT INTO commands (command, timestamp) VALUES (?, ?)", (cmd, timestamp))
    except sqlite3.Error as e:
        print(f"Error logging command: {e}")
        
def get_commands(limit: int = 10):
    try:
        with sqlite3.connect(DB_PATH) as con:
            cur = con.cursor()
            cur.execute("SELECT command, COUNT(*) FROM commands GROUP BY command ORDER BY COUNT(*) DESC LIMIT ?", (limit,))
            return cur.fetchall()
    except sqlite3.Error as e:
        print(f"Error getting commands: {e}")
        return []

def prune_commands(older_than_days: int = 90):
    try:
        with sqlite3.connect(DB_PATH) as con:
            cur = con.cursor()
            cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=older_than_days)
            cur.execute("DELETE FROM commands WHERE timestamp < ?", (cutoff.strftime("%Y-%m-%d %H:%M:%S"),))
            print(f"Pruned {cur.rowcount} commands older than {older_than_days} days")
    except sqlite3.Error as e:
        print(f"Error deleting command: {e}")