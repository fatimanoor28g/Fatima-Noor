
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

# 1. Load API key
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY is missing from .env")

# 2. Create the model
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# 3. Define the tool
@tool
def get_student_marks(student_id: str) -> str:
    """Return marks for a student ID."""

    data = {
        "001": 85,
        "002": 72
    }

    return str(data.get(student_id, "Not found"))


# 4. Create in-memory conversation memory
memory = InMemorySaver()

# 5. Create the agent
agent = create_agent(
    model=model,
    tools=[get_student_marks],
    system_prompt=(
        "You are a helpful university assistant. "
        "Your name is Fatima Noor. "
        "Use the get_student_marks tool when asked about student marks. "
        "Answer clearly and accurately."
    ),
    checkpointer=memory
)

# 6. Configure a conversation ID
config = {
    "configurable": {
        "thread_id": "student-001-chat"
    }
}

# 7. Ask the first question
result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What are the marks of student 001?"
            }
        ]
    },
    config=config
)

print("Assistant:", result["messages"][-1].content)

# 8. Ask a follow-up in the same conversation
follow_up = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What is my assistant's name?"
            }
        ]
    },
    config=config
)

print("Follow-up:", follow_up["messages"][-1].content)
