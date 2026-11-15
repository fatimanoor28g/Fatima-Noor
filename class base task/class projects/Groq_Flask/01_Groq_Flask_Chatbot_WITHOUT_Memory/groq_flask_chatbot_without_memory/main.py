
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from groq import Groq
from pydantic import BaseModel

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

app = FastAPI(title="Groq GPT-OSS 120B Chatbot")
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

MODEL_NAME = "openai/gpt-oss-120b"

SYSTEM_MESSAGE = (
    "You are an AI assistant powered by the Groq API, "
    "using the openai/gpt-oss-120b model. "
    "If asked which model you use, identify yourself as "
    "openai/gpt-oss-120b served through Groq. "
    "Never claim to be GPT-4, GPT-4 Turbo, or another model. "
    "Answer clearly and in easy language."
)

client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


class ChatRequest(BaseModel):
    message: str


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/chat")
def chat(data: ChatRequest):
    user_message = data.message.strip()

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

    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_MESSAGE},
                {"role": "user", "content": user_message}
            ],
            temperature=0.7,
            max_completion_tokens=1024
        )

        answer = completion.choices[0].message.content
        print("Actual model returned by Groq:", completion.model)
        print("Actual model returned by Groq:", completion.model)  
        return {
            "reply": answer,
            "model": MODEL_NAME
        }

    except Exception as error:
        print("Groq error:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Could not get a response from Groq."
        )
