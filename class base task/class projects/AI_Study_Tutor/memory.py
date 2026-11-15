from database import get_connection


def save_message(session_id: str, role: str, message: str):
    """Save one chat message in SQLite."""

    conn = get_connection()

    conn.execute(
        """
        INSERT INTO chat_messages (session_id, role, message)
        VALUES (?, ?, ?)
        """,
        (session_id, role, message)
    )

    conn.commit()
    conn.close()


def get_chat_history(session_id: str):
    """Retrieve conversation for a specific session."""

    conn = get_connection()

    rows = conn.execute(
        """
        SELECT role, message
        FROM chat_messages
        WHERE session_id = ?
        ORDER BY id
        """,
        (session_id,)
    ).fetchall()

    conn.close()

    return [
        {
            "role": row["role"],
            "content": row["message"]
        }
        for row in rows
    ]


def reset_chat_history(session_id: str):
    """Delete chat history for one session."""

    conn = get_connection()

    conn.execute(
        "DELETE FROM chat_messages WHERE session_id = ?",
        (session_id,)
    )

    conn.commit()
    conn.close()
    