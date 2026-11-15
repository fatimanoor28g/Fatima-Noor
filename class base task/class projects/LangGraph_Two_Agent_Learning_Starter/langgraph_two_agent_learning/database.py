"""Very small SQLite database for saved quizzes."""
import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).parent / "data" / "quizzes.sqlite3"


def init_db():
    DB_FILE.parent.mkdir(exist_ok=True)
    with sqlite3.connect(DB_FILE) as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS quizzes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                questions TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def insert_quiz(topic: str, questions: str) -> int:
    init_db()
    with sqlite3.connect(DB_FILE) as con:
        cursor = con.execute(
            "INSERT INTO quizzes (topic, questions) VALUES (?, ?)",
            (topic, questions),
        )
        return int(cursor.lastrowid)
