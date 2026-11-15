
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.tools.detective_tools import (
    EVIDENCE_ANALYST_TOOLS,
)

load_dotenv()


def get_evidence_analyst():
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

    return model.bind_tools(EVIDENCE_ANALYST_TOOLS)


EVIDENCE_ANALYST_PROMPT = """
You are the Evidence Analyst of a fictional AI Detective Workspace.

Your responsibilities:
1. Search evidence belonging to the selected case.
2. Retrieve fictional person details for that case.
3. Answer questions using retrieved evidence.
4. Never mix evidence from different cases.
5. Never invent evidence, witnesses, dates or facts.
6. Clearly distinguish verified evidence from assumptions.
7. If evidence is unavailable, say so honestly.

Use your assigned tools when needed.

All investigations and people are fictional training scenarios.
"""
