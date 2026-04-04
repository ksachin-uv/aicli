import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

DB_PATH = Path.home() / ".config" / "aicli" / "history.db"


def _connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.execute(
        "CREATE TABLE IF NOT EXISTS history ("
        "  id INTEGER PRIMARY KEY AUTOINCREMENT,"
        "  query TEXT NOT NULL,"
        "  command TEXT NOT NULL,"
        "  timestamp TEXT NOT NULL"
        ")"
    )
    return conn


def save(query: str, command: str):
    conn = _connect()
    conn.execute(
        "INSERT INTO history (query, command, timestamp) VALUES (?, ?, ?)",
        (query, command, datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()


def search(query: str) -> Optional[str]:
    conn = _connect()
    row = conn.execute(
        "SELECT command FROM history WHERE query = ? ORDER BY id DESC LIMIT 1",
        (query,),
    ).fetchone()
    conn.close()
    return row[0] if row else None


def list_recent(n: int = 20) -> list[tuple[str, str, str]]:
    conn = _connect()
    rows = conn.execute(
        "SELECT query, command, timestamp FROM history ORDER BY id DESC LIMIT ?",
        (n,),
    ).fetchall()
    conn.close()
    return rows


def clear():
    conn = _connect()
    conn.execute("DELETE FROM history")
    conn.commit()
    conn.close()
