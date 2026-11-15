

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from config import GROQ_API_KEY, MODEL_NAME
from tools.custom_tools import search_study_notes


def create_teaching_agent():
    model = ChatGroq(
        model=MODEL_NAME,
        api_key=GROQ_API_KEY,
        temperature=0.3,
        max_tokens=800
    )

    def teach(message, history=None):
        notes = search_study_notes.invoke({"query": message})

        messages = [
            SystemMessage(content="""
You are the Teaching Agent of AI Personal Study Tutor.

Your responsibilities:
1. Explain educational concepts clearly.
2. Use the supplied study notes when relevant.
3. Give simple examples.
4. Explain difficult concepts step by step.
5. Never invent information from unavailable notes.
6. Encourage students to understand concepts.

Keep answers student-friendly.
""")
        ]

        for item in (history or [])[-10:]:
            if item["role"] == "user":
                messages.append(HumanMessage(content=item["content"]))
            elif item["role"] == "assistant":
                from langchain_core.messages import AIMessage
                messages.append(AIMessage(content=item["content"]))

        messages.append(
            HumanMessage(content=f"""
Student question:
{message}

Relevant study notes:
{notes}
""")
        )

        response = model.invoke(messages)
        return response.content

    return teach
