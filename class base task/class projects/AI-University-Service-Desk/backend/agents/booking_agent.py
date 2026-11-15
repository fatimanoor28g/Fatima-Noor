
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.tools.booking_tools import (
    check_room_availability,
    create_room_booking,
)

load_dotenv()


def create_booking_agent():

    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=0,
        streaming=True,
        max_retries=1
    )

    return llm.bind_tools([
        check_room_availability,
        create_room_booking
    ])
