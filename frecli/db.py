import sqlite3
from pathlib import Path
import datetime as dt


DB_PATH = Path.home() / ".local" / "share" / "frecli" / "history.db"

def init_db():
    try:
        if not DB_PATH.parent.exists():
            DB_PATH.parent.mkdir(parents=True)
        with sqlite3.connect(DB_PATH) as con:
            cur = con.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS commands (id INTEGER PRIMARY KEY, command TEXT, timestamp TEXT)")
    except sqlite3.Error as e:
        print(f"Error initializing database: {e}")

def log_command(cmd: str):
    try:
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
