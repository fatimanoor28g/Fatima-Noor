
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from config import GROQ_API_KEY, MODEL_NAME
from tools import tools


# Initialize Groq model
llm = ChatGroq(
    model=MODEL_NAME,
    groq_api_key=GROQ_API_KEY,
    temperature=0.3
)


SYSTEM_PROMPT = """
You are an AI Study Tutor and Quiz Coach.

Your responsibilities:

1. Explain educational topics in simple language.
2. Always use search_notes first for study topics.
3. Use available database notes when relevant.
4. If notes are unavailable, explain using general knowledge.
5. Generate exactly 3 MCQs when a quiz is requested.
6. Give four options for each MCQ.
7. Do not reveal quiz answers before the student responds.
8. Save quiz results using save_quiz_result.
9. Remember previous conversation history.
10. Never invent database records.
11. Support Mathematics, Computer Science, Python
    and other educational subjects.
"""


# Create AI Study Tutor Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT
)


def extract_text(content):
    """Extract readable text from LangChain message content."""

    if isinstance(content, str):
        return content

    if isinstance(content, list):

        text_parts = []

        for block in content:

            if isinstance(block, dict):

                if block.get("type") == "text":
                    text_parts.append(block.get("text", ""))

        return "".join(text_parts)

    return ""


async def stream_agent_response(messages):
    """
    Generate AI response asynchronously.
    Yield text chunks one by one for browser streaming.
    """

    async for chunk in agent.astream(
        {"messages": messages},
        stream_mode="messages"
    ):

        message_chunk, metadata = chunk

        # Ignore tool execution messages
        if metadata.get("langgraph_node") != "model":
            continue

        content = extract_text(message_chunk.content)

        if content:
            yield content
