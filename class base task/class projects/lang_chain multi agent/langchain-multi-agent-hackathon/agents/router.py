
from agents.teaching_agent import create_teaching_agent
from agents.quiz_agent import create_quiz_agent, has_pending_quiz


class StudyTutorRouter:

    def __init__(self):
        self.teaching_agent = create_teaching_agent()
        self.quiz_agent = create_quiz_agent()

    def route(self, message, session_id, history=None):

        text = message.lower()

        quiz_keywords = [
            "quiz", "test", "question", "score",
            "evaluate", "check my answer",
            "weak topic", "weak topics",
            "practice questions"
        ]

        if (
            has_pending_quiz(session_id)
            or any(keyword in text for keyword in quiz_keywords)
        ):

            agent = "quiz_agent"

            response = self.quiz_agent(
                message,
                session_id,
                history
            )

        else:

            agent = "teaching_agent"

            response = self.teaching_agent(
                message,
                history
            )

        return {
            "agent": agent,
            "response": response
        }
