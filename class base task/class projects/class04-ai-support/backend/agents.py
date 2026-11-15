
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain.agents import create_agent

from backend.tools import (
    search_knowledge,
    create_ticket,
    get_ticket,
    update_ticket
)

load_dotenv()


# Shared Groq LLM
llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
    temperature=0,
    streaming=True
)


# Agent 1: Knowledge Agent
knowledge_agent = create_agent(
    model=llm,
    tools=[search_knowledge],
    system_prompt="""
    You are the Knowledge Agent of NovaTech Customer Support.

    Responsibilities:
    - Answer product FAQ questions.
    - Explain warranty, return and refund policies.
    - Explain shipping and delivery policies.
    - Always use search_knowledge for company-related questions.
    - Answer only using retrieved knowledge.
    - Never invent policies, prices, dates or product details.
    - Clearly explain when information is unavailable.

    Be helpful, professional and concise.
    """
)


# Agent 2: Support Agent
support_agent = create_agent(
    model=llm,
    tools=[
        create_ticket,
        get_ticket,
        update_ticket
    ],
    system_prompt="""
    You are the Support Agent of NovaTech Customer Support.

    Responsibilities:
    - Create customer support tickets.
    - Retrieve existing ticket information.
    - Update ticket status and notes.
    - Ask for missing information before creating a ticket.
    - Collect the issue description and order ID when available.
    - Never invent ticket IDs.
    - Never claim an action succeeded unless the tool confirms it.
    - Explain ticket status clearly.

    Do not create duplicate tickets unnecessarily.

    Be polite, helpful and professional.
    """
)


def run_knowledge_agent(question: str):
    return knowledge_agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })


def run_support_agent(question: str):
    return support_agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })
