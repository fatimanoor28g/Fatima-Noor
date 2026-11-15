
from database.db import get_connection


def save_message(session_id, role, content):
    """Save one chat message for a student session."""

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO chat_messages (session_id, role, content)
            VALUES (?, ?, ?)
            """,
            (session_id, role, content)
        )


def get_chat_history(session_id, limit=10):
    """Retrieve the latest messages in chronological order."""

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT role, content
            FROM chat_messages
            WHERE session_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (session_id, limit)
        ).fetchall()

    return [
        {"role": row["role"], "content": row["content"]}
        for row in reversed(rows)
    ]


def clear_chat_history(session_id):
    """Delete chat history for one session."""

    with get_connection() as conn:
        conn.execute(
            "DELETE FROM chat_messages WHERE session_id = ?",
            (session_id,)
        )
