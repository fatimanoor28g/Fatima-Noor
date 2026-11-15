
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.agents import (
    knowledge_agent,
    support_agent
)

load_dotenv()


class AgentRouter:

    def __init__(self):

        self.router_llm = ChatGroq(
            model=os.getenv(
                "GROQ_MODEL",
                "openai/gpt-oss-120b"
            ),
            temperature=0,
            streaming=True
        )

        # Both AI agents
        self.knowledge_agent = knowledge_agent
        self.support_agent = support_agent

    def route_message(self, message: str) -> str:
        """Select the appropriate agent for a customer message."""

        prompt = f"""
        Classify the customer message into exactly one category.

        KNOWLEDGE:
        Product information, warranty, shipping,
        delivery, returns and refund policies.

        SUPPORT:
        Creating tickets, checking ticket status,
        updating tickets and reporting customer issues.

        GENERAL:
        Greetings and unrelated messages.

        Customer message:
        {message}

        Return exactly one word:
        KNOWLEDGE, SUPPORT, or GENERAL.
        """

        response = self.router_llm.invoke(prompt)

        category = response.content

        if isinstance(category, list):
            category = " ".join(
                str(item.get("text", ""))
                for item in category
                if isinstance(item, dict)
            )

        category = str(category).strip().upper()

        if "SUPPORT" in category:
            return "SUPPORT"

        if "KNOWLEDGE" in category:
            return "KNOWLEDGE"

        return "GENERAL"
