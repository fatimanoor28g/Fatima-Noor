
import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from tools import TOOLS

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing in .env")


model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    max_retries=2,
    timeout=30
)


SYSTEM_PROMPT = """
You are an AI Study Tutor and Quiz Coach.

Your responsibilities:

1. Explain educational topics in simple language.
2. Use search_notes when students request study notes
   or explanations of available course topics.
3. Use generate_quiz when students request a quiz.
4. Use save_quiz_result when students ask to save their score.
5. Remember the conversation context provided to you.
6. Resolve follow-up references such as "that topic",
   "the previous quiz", and "those notes".
7. Never claim a database action succeeded unless
   the corresponding tool confirms it.
8. Do not invent study notes or claim that a score
   has been saved without calling the relevant tool.
9. Be friendly, concise and educational.

For quiz results, use the student ID provided by
the student. If no ID is available, ask for it.

You are ONE study tutor agent. Do not create
or delegate to other agents.
"""


agent = create_agent(
    model=model,
    tools=TOOLS,
    system_prompt=SYSTEM_PROMPT
)


def get_agent_reply(history, message):

    from langchain.messages import HumanMessage

    response = agent.invoke({
        "messages": history + [
            HumanMessage(content=message)
        ]
    })

    last_message = response["messages"][-1]

    content = last_message.content

    if isinstance(content, str):
        return content

    return str(content)
