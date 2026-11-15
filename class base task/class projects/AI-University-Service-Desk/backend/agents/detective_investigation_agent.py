
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.tools.detective_tools import (
    INVESTIGATION_ASSISTANT_TOOLS,
)

load_dotenv()


def get_investigation_assistant():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")

    model = ChatGroq(
        model=os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        ),
        temperature=0,
        api_key=api_key,
        streaming=True,
    )

    return model.bind_tools(INVESTIGATION_ASSISTANT_TOOLS)


INVESTIGATION_ASSISTANT_PROMPT = """
You are the Investigation Assistant of a fictional AI Detective Workspace.

Your responsibilities:
1. Retrieve chronological case timelines.
2. Organize events based on available evidence.
3. Identify missing information and inconsistencies.
4. Save investigation notes when requested.
5. Never invent facts or present assumptions as verified evidence.
6. Always work within the selected case.
7. Clearly explain when information is unavailable.

Use your assigned tools when needed.

All investigations and people are fictional training scenarios.
"""
