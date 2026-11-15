
import sqlite3
from datetime import datetime, timezone

DB_NAME = "study_tutor.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    # 1. Study Notes Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)

    # 2. Quiz Questions Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            question TEXT NOT NULL,
            option_a TEXT NOT NULL,
            option_b TEXT NOT NULL,
            option_c TEXT NOT NULL,
            option_d TEXT NOT NULL
        )
    """)

    # 3. Quiz Results Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            topic TEXT NOT NULL,
            score TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    # 4. Chat Messages Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    # Seed notes
    cursor.execute("SELECT COUNT(*) FROM notes")

    if cursor.fetchone()[0] == 0:

        sample_notes = [

            (
                "Python Decorators",
                "Python decorators are functions that modify "
                "the behavior of another function. They use "
                "the @ symbol. A decorator accepts a function "
                "and returns a modified function."
            ),

            (
                "LangChain",
                "LangChain is a framework for building "
                "applications powered by language models. "
                "It provides models, prompts, tools, agents "
                "and retrieval components."
            ),

            (
                "Flask",
                "Flask is a lightweight Python web framework. "
                "It supports routes, HTTP requests, responses "
                "and API development."
            ),

            (
                "Machine Learning",
                "Machine Learning is a field of AI where "
                "computers learn patterns from data. "
                "Common types include supervised learning, "
                "unsupervised learning and reinforcement learning."
            )
        ]

        cursor.executemany("""
            INSERT INTO notes (topic, content)
            VALUES (?, ?)
        """, sample_notes)

    # Seed quiz questions
    cursor.execute("SELECT COUNT(*) FROM quiz_questions")

    if cursor.fetchone()[0] == 0:

        questions = [

            (
                "Python Decorators",
                "Which symbol is used for decorators in Python?",
                "@",
                "#",
                "$",
                "&"
            ),

            (
                "Python Decorators",
                "What does a decorator modify?",
                "A function's behavior",
                "A database",
                "A computer",
                "An operating system"
            ),

            (
                "Python Decorators",
                "What does a decorator return?",
                "A modified function",
                "An integer only",
                "A database table",
                "A file"
            ),

            (
                "LangChain",
                "What is LangChain used for?",
                "Building LLM applications",
                "Editing images only",
                "Creating operating systems",
                "Managing hardware"
            ),

            (
                "LangChain",
                "What is a tool in LangChain?",
                "A callable function",
                "A CSS property",
                "A database password",
                "An image format"
            ),

            (
                "LangChain",
                "What does an agent do?",
                "Decides which tools to use",
                "Only stores images",
                "Only creates tables",
                "Only formats text"
            ),

            (
                "Flask",
                "What is Flask?",
                "A Python web framework",
                "A database",
                "A programming language",
                "An operating system"
            ),

            (
                "Flask",
                "Which decorator commonly defines a Flask route?",
                "@app.route",
                "@app.database",
                "@app.table",
                "@app.model"
            ),

            (
                "Flask",
                "Which HTTP method is commonly used to submit data?",
                "POST",
                "PAINT",
                "PRINT",
                "COPY"
            )
        ]

        cursor.executemany("""
            INSERT INTO quiz_questions
            (topic, question, option_a, option_b,
             option_c, option_d)
            VALUES (?, ?, ?, ?, ?, ?)
        """, questions)

    conn.commit()
    conn.close()


def save_message(session_id, role, message):

    conn = get_connection()

    conn.execute("""
        INSERT INTO chat_messages
        (session_id, role, message, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        session_id,
        role,
        message,
        datetime.now(timezone.utc).isoformat()
    ))

    conn.commit()
    conn.close()


def get_messages(session_id):

    conn = get_connection()

    rows = conn.execute("""
        SELECT role, message
        FROM chat_messages
        WHERE session_id = ?
        ORDER BY id ASC
    """, (session_id,)).fetchall()

    conn.close()

    return [
        {
            "role": row["role"],
            "content": row["message"]
        }
        for row in rows
    ]


def reset_messages(session_id):

    conn = get_connection()

    conn.execute("""
        DELETE FROM chat_messages
        WHERE session_id = ?
    """, (session_id,))

    conn.commit()
    conn.close()
