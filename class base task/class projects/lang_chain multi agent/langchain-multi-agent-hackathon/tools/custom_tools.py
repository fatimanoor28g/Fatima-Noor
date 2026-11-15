
import json
from pathlib import Path

from langchain.tools import tool
from database.db import get_connection

BASE_DIR = Path(__file__).resolve().parent.parent
NOTES_FILE = BASE_DIR / "data" / "study_notes.txt"


@tool
def search_study_notes(query: str) -> str:
    """Search the local study notes for a given educational topic or keyword."""

    if not query.strip():
        return "Please provide a topic to search."

    if not NOTES_FILE.exists():
        return "Study notes file not found."

    content = NOTES_FILE.read_text(encoding="utf-8")
    sections = content.split("TOPIC:")

    matches = [
        section.strip()
        for section in sections
        if query.lower() in section.lower()
    ]

    if not matches:
        return f"No study notes found for: {query}"

    return "\n\n".join(matches)


@tool
def generate_quiz(topic: str) -> str:
    """Generate a short practice quiz for a supported study topic."""

    quizzes = {
        "linear algebra": [
            {
                "question": "What is a vector?",
                "options": ["A list of numbers", "A database", "A loop"],
                "answer": "A list of numbers"
            },
            {
                "question": "What is a matrix?",
                "options": [
                    "A rectangular arrangement of numbers",
                    "A single variable",
                    "A Python function"
                ],
                "answer": "A rectangular arrangement of numbers"
            }
        ],
        "probability": [
            {
                "question": "What is the probability of heads on a fair coin?",
                "options": ["1/2", "1/4", "1"],
                "answer": "1/2"
            },
            {
                "question": "What is the range of probability?",
                "options": ["0 to 1", "1 to 10", "-1 to 1"],
                "answer": "0 to 1"
            }
        ],
        "calculus": [
            {
                "question": "What is the derivative of x squared?",
                "options": ["2x", "x", "x cubed"],
                "answer": "2x"
            },
            {
                "question": "What does a derivative measure?",
                "options": [
                    "Rate of change",
                    "Probability",
                    "Matrix size"
                ],
                "answer": "Rate of change"
            }
        ],
        "python": [
            {
                "question": "What is used to store data in Python?",
                "options": ["Variable", "Browser", "Database only"],
                "answer": "Variable"
            },
            {
                "question": "Which structure stores multiple items?",
                "options": ["List", "Integer", "Boolean"],
                "answer": "List"
            }
        ]
    }

    normalized_topic = topic.strip().lower()

    for key, questions in quizzes.items():
        if key in normalized_topic or normalized_topic in key:
            return json.dumps({
                "topic": key,
                "questions": questions
            })

    return "No quiz is available for this topic yet."


@tool
def save_quiz_score(
    session_id: str,
    topic: str,
    score: int,
    total_questions: int
) -> str:
    """Save a student's quiz score and update their topic progress in SQLite."""

    if not session_id.strip() or not topic.strip():
        return "Session ID and topic are required."

    if total_questions <= 0 or not 0 <= score <= total_questions:
        return "Invalid quiz score."

    percentage = (score / total_questions) * 100

    if percentage < 60:
        mastery = "Needs Practice"
    elif percentage < 80:
        mastery = "Improving"
    else:
        mastery = "Good"

    with get_connection() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO students (session_id) VALUES (?)",
            (session_id,)
        )

        student = conn.execute(
            "SELECT id FROM students WHERE session_id = ?",
            (session_id,)
        ).fetchone()

        student_id = student["id"]

        conn.execute(
            """
            INSERT INTO quiz_attempts
            (student_id, topic_name, score, total_questions)
            VALUES (?, ?, ?, ?)
            """,
            (student_id, topic, score, total_questions)
        )

        conn.execute(
            """
            INSERT INTO topics (student_id, topic_name, mastery_level)
            VALUES (?, ?, ?)
            ON CONFLICT DO NOTHING
            """,
            (student_id, topic, mastery)
        )

        conn.execute(
            """
            UPDATE topics
            SET mastery_level = ?
            WHERE student_id = ? AND topic_name = ?
            """,
            (mastery, student_id, topic)
        )

    return json.dumps({
        "saved": True,
        "topic": topic,
        "score": score,
        "total": total_questions,
        "percentage": round(percentage, 2),
        "mastery": mastery
    })


@tool
def get_weak_topics(session_id: str) -> str:
    """Retrieve topics that need more practice for a particular student session."""

    with get_connection() as conn:
        student = conn.execute(
            "SELECT id FROM students WHERE session_id = ?",
            (session_id,)
        ).fetchone()

        if student is None:
            return "No student records found."

        rows = conn.execute(
            """
            SELECT topic_name, mastery_level
            FROM topics
            WHERE student_id = ?
            AND mastery_level IN ('Needs Practice', 'Improving')
            """,
            (student["id"],)
        ).fetchall()

    if not rows:
        return "No weak topics found. Keep learning!"

    return json.dumps([
        {
            "topic": row["topic_name"],
            "mastery": row["mastery_level"]
        }
        for row in rows
    ])


STUDY_TOOLS = [
    search_study_notes,
    generate_quiz,
    save_quiz_score,
    get_weak_topics
]