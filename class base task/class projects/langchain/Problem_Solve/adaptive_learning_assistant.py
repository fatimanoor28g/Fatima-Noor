
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ConfigDict, field_validator
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. CONFIGURATION
load_dotenv()

MODEL_CONFIG = {
    "model": "openai/gpt-oss-120b",
    "temperature": 0,
    "timeout": 30,
    "max_retries": 2,
    "max_tokens": 1200,
}

VALID_LEVELS = {"beginner", "intermediate", "advanced"}
VALID_MODES = {"explanation", "revision notes", "quiz"}


# 2. STRUCTURED QUIZ OUTPUT
class QuizQuestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question: str = Field(description="The quiz question")
    choices: list[str] = Field(
        description="Exactly four different answer choices"
    )
    correct_answer: str = Field(
        description="Must exactly match one of the four choices"
    )
    explanation: str = Field(
        description="Explain why the correct answer is correct"
    )

    @field_validator("choices")
    @classmethod
    def validate_choices(cls, choices):
        if len(choices) != 4:
            raise ValueError("Quiz must contain exactly four choices.")
        if len(set(choices)) != 4:
            raise ValueError("Choices must be different.")
        return choices

    @field_validator("correct_answer")
    @classmethod
    def validate_answer(cls, answer, info):
        choices = info.data.get("choices", [])
        if answer not in choices:
            raise ValueError("Correct answer must match a choice.")
        return answer


# 3. CREATE GROQ MODEL
api_key = os.getenv("GROQ_API_KEY")

if not api_key or api_key == "your_actual_groq_api_key":
    raise RuntimeError(
        "GROQ_API_KEY missing. Add your real API key to the .env file."
    )

model = ChatGroq(**MODEL_CONFIG)


# 4. CHAT PROMPT TEMPLATE: SYSTEM + HUMAN
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an adaptive AI learning assistant. "
        "Teach accurately according to the student's level and goal. "
        "For explanations, teach step by step using simple language. "
        "For revision notes, use headings and concise bullet points. "
        "For quizzes, create one clear question with four distinct choices. "
        "Follow the required structured output format for quiz mode."
    ),
    (
        "human",
        "Topic: {topic}\n"
        "Student level: {level}\n"
        "Learning goal: {goal}\n"
        "Output mode: {mode}"
    )
])


# 5. RUNNABLE PIPELINES
text_chain = prompt | model | StrOutputParser()

quiz_model = model.with_structured_output(QuizQuestion)
quiz_chain = prompt | quiz_model


# 6. VALIDATE BEFORE CALLING THE MODEL
def validate_input(topic, level, goal, mode):
    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("Topic cannot be empty.")

    if not isinstance(level, str):
        raise ValueError(
            "Level must be beginner, intermediate, or advanced."
        )

    if level.strip().lower() not in VALID_LEVELS:
        raise ValueError(
            "Invalid level. Use beginner, intermediate, or advanced."
        )

    if not isinstance(goal, str) or not goal.strip():
        raise ValueError("Learning goal cannot be empty.")

    if not isinstance(mode, str):
        raise ValueError(
            "Mode must be explanation, revision notes, or quiz."
        )

    if mode.strip().lower() not in VALID_MODES:
        raise ValueError(
            "Invalid mode. Use explanation, revision notes, or quiz."
        )


# 7. RUN THE ASSISTANT
def run_assistant(topic, level, goal, mode):
    # Validation happens before any model request
    validate_input(topic, level, goal, mode)

    inputs = {
        "topic": topic.strip(),
        "level": level.strip().lower(),
        "goal": goal.strip(),
        "mode": mode.strip().lower(),
    }

    print("\n--- Adaptive AI Learning Assistant ---\n")

    if inputs["mode"] == "explanation":
        print("Explanation (streaming):\n")
        for chunk in text_chain.stream(inputs):
            print(chunk, end="", flush=True)
        print("\n")

    elif inputs["mode"] == "revision notes":
        result = text_chain.invoke(inputs)
        print("Revision Notes:\n")
        print(result)

    elif inputs["mode"] == "quiz":
        result = quiz_chain.invoke(inputs)

        print("Quiz Question:\n")
        print(result.question)

        print("\nChoices:")
        for number, choice in enumerate(result.choices, start=1):
            print(f"{number}. {choice}")

        print("\nCorrect answer:", result.correct_answer)
        print("Explanation:", result.explanation)


# 8. USER INPUT
if __name__ == "__main__":
    print("Adaptive AI Learning Assistant")
    print("Levels: beginner, intermediate, advanced")
    print("Modes: explanation, revision notes, quiz\n")

    topic = input("Enter topic: ")
    level = input("Enter student level: ")
    goal = input("Enter learning goal: ")
    mode = input("Enter output mode: ")

    try:
        run_assistant(topic, level, goal, mode)

    except (ValueError, RuntimeError) as error:
        print(f"\nInput/Configuration Error: {error}")

    except Exception as error:
        print(f"\nRequest failed: {error}")
        print("Check your API key, internet, and model support.")
