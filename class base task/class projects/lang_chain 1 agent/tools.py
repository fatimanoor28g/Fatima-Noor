
from langchain.tools import tool
from database import get_connection


@tool
def search_notes(topic: str) -> str:
    """Search the SQLite study notes database for a given topic."""

    conn = get_connection()

    rows = conn.execute("""
        SELECT topic, content
        FROM notes
        WHERE topic LIKE ? OR content LIKE ?
    """, (f"%{topic}%", f"%{topic}%")).fetchall()

    conn.close()

    if not rows:
        return f"No study notes found for {topic}."

    result = []

    for row in rows:
        result.append(
            f"Topic: {row['topic']}\n"
            f"Notes: {row['content']}"
        )

    return "\n\n".join(result)


@tool
def generate_quiz(topic: str) -> str:
    """Retrieve three quiz questions for a topic from SQLite."""

    conn = get_connection()

    rows = conn.execute("""
        SELECT question, option_a, option_b,
               option_c, option_d
        FROM quiz_questions
        WHERE topic LIKE ?
        ORDER BY id
        LIMIT 3
    """, (f"%{topic}%",)).fetchall()

    conn.close()

    if not rows:
        return f"No quiz questions available for {topic}."

    quiz = []

    for number, row in enumerate(rows, start=1):

        quiz.append(
            f"Question {number}: {row['question']}\n"
            f"A. {row['option_a']}\n"
            f"B. {row['option_b']}\n"
            f"C. {row['option_c']}\n"
            f"D. {row['option_d']}"
        )

    return "\n\n".join(quiz)


@tool
def save_quiz_result(
    student_id: str,
    topic: str,
    score: str
) -> str:
    """Save a student's quiz score into the SQLite database."""

    if not student_id.strip():
        return "Student ID is required."

    if not topic.strip():
        return "Topic is required."

    if not score.strip():
        return "Quiz score is required."

    conn = get_connection()

    conn.execute("""
        INSERT INTO quiz_results
        (student_id, topic, score, created_at)
        VALUES (?, ?, ?, datetime('now'))
    """, (student_id, topic, score))

    conn.commit()
    conn.close()

    return (
        f"Quiz result successfully saved. "
        f"Student: {student_id}, "
        f"Topic: {topic}, Score: {score}"
    )


TOOLS = [
    search_notes,
    generate_quiz,
    save_quiz_result
]
