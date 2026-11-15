
import sqlite3
import uuid
from pathlib import Path
from datetime import datetime, timezone


# Database file project ke main folder mein banegi
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "support.db"


def get_connection():
    """Create and return a database connection."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create all required database tables."""

    connection = get_connection()
    cursor = connection.cursor()

    # 1. Customer support tickets
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            ticket_id TEXT PRIMARY KEY,
            order_id TEXT,
            issue TEXT NOT NULL,
            status TEXT DEFAULT 'OPEN',
            notes TEXT DEFAULT '',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)

    # 2. Chat conversation history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    # 3. Uploaded document metadata
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            chunks_count INTEGER DEFAULT 0,
            uploaded_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


def create_ticket(issue, order_id=None):
    """Create a new customer support ticket."""

    ticket_id = str(uuid.uuid4())
    current_time = datetime.now(timezone.utc).isoformat()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tickets (
            ticket_id,
            order_id,
            issue,
            status,
            notes,
            created_at,
            updated_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        ticket_id,
        order_id,
        issue,
        "OPEN",
        "",
        current_time,
        current_time
    ))

    connection.commit()
    connection.close()

    return {
        "ticket_id": ticket_id,
        "order_id": order_id,
        "issue": issue,
        "status": "OPEN"
    }


def get_ticket(ticket_id):
    """Retrieve a ticket using its ID."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    )

    ticket = cursor.fetchone()
    connection.close()

    return dict(ticket) if ticket else None


def update_ticket(ticket_id, status=None, notes=None):
    """Update an existing ticket."""

    allowed_statuses = {
        "OPEN",
        "IN_PROGRESS",
        "RESOLVED",
        "CLOSED"
    }

    ticket = get_ticket(ticket_id)

    if not ticket:
        return None

    if status is not None and status not in allowed_statuses:
        raise ValueError("Invalid ticket status.")

    new_status = status if status is not None else ticket["status"]
    new_notes = notes if notes is not None else ticket["notes"]

    current_time = datetime.now(timezone.utc).isoformat()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status = ?,
            notes = ?,
            updated_at = ?
        WHERE ticket_id = ?
    """, (
        new_status,
        new_notes,
        current_time,
        ticket_id
    ))

    connection.commit()
    connection.close()

    return get_ticket(ticket_id)


def save_message(session_id, role, content):
    """Save a chat message."""

    current_time = datetime.now(timezone.utc).isoformat()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO chat_messages (
            session_id,
            role,
            content,
            created_at
        )
        VALUES (?, ?, ?, ?)
    """, (
        session_id,
        role,
        content,
        current_time
    ))

    connection.commit()
    connection.close()


def get_messages(session_id):
    """Get all messages belonging to a conversation."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT role, content, created_at
        FROM chat_messages
        WHERE session_id = ?
        ORDER BY id ASC
    """, (session_id,))

    messages = [dict(row) for row in cursor.fetchall()]
    connection.close()

    return messages


def save_document(filename, chunks_count):
    """Save uploaded document information."""

    uploaded_at = datetime.now(timezone.utc).isoformat()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO documents (
            filename,
            chunks_count,
            uploaded_at
        )
        VALUES (?, ?, ?)
    """, (
        filename,
        chunks_count,
        uploaded_at
    ))

    connection.commit()
    connection.close()


def get_documents():
    """Return all uploaded document records."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, filename, chunks_count, uploaded_at
        FROM documents
        ORDER BY id DESC
    """)

    documents = [dict(row) for row in cursor.fetchall()]
    connection.close()

    return documents
