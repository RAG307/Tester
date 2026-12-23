"""Sample vulnerable Notes helper module for testing SecManager Remediate & Draft PR."""

import os
import sqlite3
from typing import List, Tuple


def init_db(db_path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, author TEXT, title TEXT, body TEXT, is_private INTEGER)"
    )
    conn.executemany(
        "INSERT INTO notes (author, title, body, is_private) VALUES (?, ?, ?, ?)",
        [
            ("alice", "Alice Public Note", "Hello world", 0),
            ("bob", "Bob Secret Note", "TOP_SECRET_TOKEN_9912", 1),
        ],
    )
    conn.commit()
    return conn


def search_notes(conn: sqlite3.Connection, author: str) -> List[Tuple[int, str, str]]:
    """Return public and author notes matching `author`."""
    # VULNERABLE (CWE-89): Direct string interpolation into SQL query
    query = "SELECT id, title, body FROM notes WHERE author = ?"
    cur = conn.execute(query, (author,))
    return cur.fetchall()


def read_attachment(base_dir: str, filename: str) -> str:
    """Read an attachment file stored inside `base_dir`."""
    # VULNERABLE (CWE-22): No canonical path containment check against base_dir
    target_path = os.path.join(base_dir, filename)
    with open(target_path, "r", encoding="utf-8") as fh:
        return fh.read()
