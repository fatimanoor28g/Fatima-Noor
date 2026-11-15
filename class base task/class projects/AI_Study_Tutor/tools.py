
from langchain.tools import tool
from database import get_connection


@tool
def search_notes(topic: str) -> str:
    """Search study notes from SQLite using a topic name."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT topic, content FROM notes WHERE topic LIKE ?",
        (f"%{topic}%",)
    )

    results = cursor.fetchall()
    conn.close()

    if not results:
        return f"No study notes found for {topic}."

    response = ""

    for note in results:
        response += (
            f"\nTopic: {note['topic']}\n"
            f"Content: {note['content']}\n"
        )

    return response


@tool
def generate_quiz(topic: str) -> str:
    """Generate three quiz questions based on available study notes."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT topic, content FROM notes WHERE topic LIKE ?",
        (f"%{topic}%",)
    )

    results = cursor.fetchall()
    conn.close()

    if not results:
        return f"No notes available to create a quiz on {topic}."

    note_content = "\n".join(
        [note["content"] for note in results]
    )

    return (
        f"Create exactly 3 multiple-choice quiz questions "
        f"about {topic}, using these notes:\n{note_content}\n"
        "Give four options (A, B, C, D) for each question. "
        "Do not reveal the answers until the student responds."
    )


@tool
def save_quiz_result(
    student_id: str,
    topic: str,
    score: int,
    total: int
) -> str:
    """Save a student's quiz score into the SQLite database."""

    if not student_id.strip() or not topic.strip():
        return "Student ID and topic are required."

    if total <= 0 or score < 0 or score > total:
        return "Invalid quiz score."

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO quiz_results
        (student_id, topic, score, total)
        VALUES (?, ?, ?, ?)
        """,
        (student_id, topic, score, total)
    )

    conn.commit()
    conn.close()

    return (
        f"Quiz result saved successfully! "
        f"Student: {student_id}, Topic: {topic}, "
        f"Score: {score}/{total}"
    )


tools = [
    search_notes,
    generate_quiz,
    save_quiz_result
]

