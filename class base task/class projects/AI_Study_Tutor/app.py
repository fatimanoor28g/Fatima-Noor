
import traceback
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from database import init_db
from memory import (
    save_message,
    get_chat_history,
    reset_chat_history
)
from agent import stream_agent_response


BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    print("Database initialized successfully!")
    yield


app = FastAPI(
    title="AI Study Tutor",
    lifespan=lifespan
)


app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


@app.get("/")
async def home():
    return FileResponse(
        BASE_DIR / "templates" / "index.html"
    )


@app.get("/history")
async def chat_history(session_id: str):
    return {
        "session_id": session_id,
        "messages": get_chat_history(session_id)
    }


class ResetRequest(BaseModel):
    session_id: str


@app.post("/reset")
async def reset_chat(data: ResetRequest):

    reset_chat_history(data.session_id)

    return {
        "success": True,
        "message": "Chat history cleared."
    }


@app.websocket("/ws/{session_id}")
async def websocket_chat(
    websocket: WebSocket,
    session_id: str
):

    await websocket.accept()

    print(f"WebSocket connected: {session_id}")

    try:

        while True:

            user_message = await websocket.receive_text()
            user_message = user_message.strip()

            if not user_message:

                await websocket.send_json({
                    "type": "error",
                    "error": "Please enter a message."
                })

                continue

            try:

                # Save student message
                save_message(
                    session_id,
                    "user",
                    user_message
                )

                print(f"\nUser: {user_message}")
                print("Tutor is streaming...")

                # Load complete conversation history
                messages = get_chat_history(session_id)

                # Tell browser that response is starting
                await websocket.send_json({
                    "type": "start"
                })

                full_response = ""

                # Stream AI response directly to browser
                async for text_chunk in stream_agent_response(messages):

                    full_response += text_chunk

                    await websocket.send_json({
                        "type": "chunk",
                        "content": text_chunk
                    })

                # Save complete assistant response once
                if full_response.strip():

                    save_message(
                        session_id,
                        "assistant",
                        full_response
                    )

                else:

                    full_response = (
                        "I could not generate a response. "
                        "Please try again."
                    )

                    save_message(
                        session_id,
                        "assistant",
                        full_response
                    )

                    await websocket.send_json({
                        "type": "chunk",
                        "content": full_response
                    })

                print("\nResponse completed.\n")

                # Notify browser that streaming is finished
                await websocket.send_json({
                    "type": "done"
                })

            except Exception as error:

                print("\nAGENT ERROR:")
                print(error)
                traceback.print_exc()

                await websocket.send_json({
                    "type": "error",
                    "error": "The tutor could not process your message. "
                             "Please check the server terminal."
                })

    except WebSocketDisconnect:

        print(f"WebSocket disconnected: {session_id}")

    except Exception as error:

        print("WebSocket Error:", error)
        traceback.print_exc()
