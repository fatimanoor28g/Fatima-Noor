
from langchain.messages import HumanMessage, AIMessage

from database import get_messages


def load_chat_history(session_id):

    stored_messages = get_messages(session_id)

    history = []

    for message in stored_messages:

        if message["role"] == "user":

            history.append(
                HumanMessage(content=message["content"])
            )

        elif message["role"] == "assistant":

            history.append(
                AIMessage(content=message["content"])
            )

    return history
