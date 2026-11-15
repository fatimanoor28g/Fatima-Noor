
import os
import re

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from groq import Groq
from pydantic import BaseModel

from memory import get_memory, add_message, clear_memory


# 1. Load API key
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# 2. Create FastAPI app
app = FastAPI(
    title="Groq GPT-OSS 120B Chatbot with Memory"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

templates = Jinja2Templates(directory="templates")


# 3. Groq client
client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


# 4. Model settings
MODEL_NAME = "openai/gpt-oss-120b"

SYSTEM_MESSAGE = (
    "You are an AI assistant powered by Groq, "
    "using the openai/gpt-oss-120b model. "
    "Answer clearly and in easy language."
)


# 5. Validate chat ID
CHAT_ID_PATTERN = re.compile(r"^[A-Za-z0-9-]{8,80}$")


def valid_chat_id(chat_id):
    return bool(CHAT_ID_PATTERN.fullmatch(chat_id))


# 6. Request models
class ChatRequest(BaseModel):
    chat_id: str
    message: str


class ClearMemoryRequest(BaseModel):
    chat_id: str


# 7. Home page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# 8. Chat API
@app.post("/chat")
def chat(data: ChatRequest):

    chat_id = data.chat_id.strip()
    user_message = data.message.strip()

    if not valid_chat_id(chat_id):
        raise HTTPException(
            status_code=400,
            detail="A valid chat_id is required."
        )

    if not user_message:
        raise HTTPException(
            status_code=400,
            detail="Please type a message."
        )

    if client is None:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY is missing."
        )

    history = get_memory(chat_id)

    messages = [
        {
            "role": "system",
            "content": SYSTEM_MESSAGE
        }
    ]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=0.7,
            max_completion_tokens=1024
        )

        answer = completion.choices[0].message.content

        if not answer:
            answer = "I could not generate a response."

        # Save conversation in memory
        add_message(chat_id, "user", user_message)
        add_message(chat_id, "assistant", answer)

        return {
            "reply": answer,
            "model": MODEL_NAME,
            "chat_id": chat_id,
            "memory_messages": len(get_memory(chat_id))
        }

    except Exception as error:
        print("Groq error:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Could not get a response from Groq."
        )


# 9. Clear conversation memory
@app.post("/clear-memory")
def clear_chat(data: ClearMemoryRequest):

    chat_id = data.chat_id.strip()

    if not valid_chat_id(chat_id):
        raise HTTPException(
            status_code=400,
            detail="A valid chat_id is required."
        )

    clear_memory(chat_id)

    return {
        "status": "success",
        "message": "Memory cleared successfully.",
        "memory_messages": 0
    }
