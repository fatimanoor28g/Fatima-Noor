
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.tools.knowledge_tool import search_university_knowledge

load_dotenv()


def create_knowledge_agent():

    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=0,
        streaming=True,
        max_retries=1
    )

    return llm.bind_tools([
        search_university_knowledge
    ])

