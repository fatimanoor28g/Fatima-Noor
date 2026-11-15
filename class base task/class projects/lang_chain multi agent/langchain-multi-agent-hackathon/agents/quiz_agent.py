
import json
import re

from tools.custom_tools import (
    generate_quiz,
    save_quiz_score,
    get_weak_topics
)

PENDING_QUIZZES = {}


def has_pending_quiz(session_id):
    return session_id in PENDING_QUIZZES


def quiz(message, session_id, history=None):

    # Check whether the student is answering an existing quiz.
    if session_id in PENDING_QUIZZES:

        questions = PENDING_QUIZZES[session_id]["questions"]

        answers = re.findall(
            r'(\d+)\s*[\).:\-]?\s*([A-C])',
            message.upper()
        )

        submitted = {
            int(number): option
            for number, option in answers
        }

        if len(submitted) != len(questions) or set(submitted) != set(range(1, len(questions) + 1)):
            return (
                "Please submit all answers in this format: "
                "1A, 2B"
            )

        score = 0
        feedback = []

        for index, question in enumerate(questions, start=1):

            selected = submitted[index]
            correct_index = question["options"].index(
                question["answer"]
            )
            correct_option = chr(65 + correct_index)

            if selected == correct_option:
                score += 1
                result = "Correct"
            else:
                result = f"Incorrect. Correct answer: {correct_option}"

            feedback.append(
                f"Question {index}: {result}"
            )

        # Save the result using the actual database tool.
        saved_result = save_quiz_score.invoke({
            "session_id": session_id,
            "topic": PENDING_QUIZZES[session_id]["topic"],
            "score": score,
            "total_questions": len(questions)
        })

        PENDING_QUIZZES.pop(session_id)

        weak_topics = get_weak_topics.invoke({
            "session_id": session_id
        })

        return (
            f"Quiz completed!\n\n"
            f"Your score: {score}/{len(questions)}\n\n"
            + "\n".join(feedback)
            + f"\n\nDatabase result: {saved_result}"
            + f"\n\nYour weak topics: {weak_topics}"
        )

    # Generate a new quiz.
    quiz_data = generate_quiz.invoke({
        "topic": message
    })

    try:
        data = json.loads(quiz_data)
    except (ValueError, TypeError):
        return quiz_data

    questions = data["questions"]
    topic = data["topic"]

    PENDING_QUIZZES[session_id] = {
        "topic": topic,
        "questions": questions
    }

    output = [f"Practice Quiz: {topic.title()}\n"]

    for index, question in enumerate(questions, start=1):

        output.append(f"{index}. {question['question']}")

        for option_index, option in enumerate(question["options"]):
            letter = chr(65 + option_index)
            output.append(f"   {letter}. {option}")

        output.append("")

    output.append("Submit your answers like this: 1A, 2B")

    return "\n".join(output)


def create_quiz_agent():
    return quiz
