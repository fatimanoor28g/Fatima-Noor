
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.tools.complaint_tools import (
    create_complaint,
    get_complaint,
    update_complaint_status,
)

load_dotenv()


def create_complaint_agent():

    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=0,
        streaming=True,
        max_retries=1
    )

    return llm.bind_tools([
        create_complaint,
        get_complaint,
        update_complaint_status
    ])
