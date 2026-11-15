
from pathlib import Path

from fastapi import (
    FastAPI,
    WebSocket,
    WebSocketDisconnect,
    UploadFile,
    File,
    HTTPException
)
from fastapi.staticfiles import StaticFiles

from langchain_core.messages import AIMessageChunk
from langchain_core.documents import Document

from backend.router import AgentRouter
from backend.database import (
    init_db,
    save_message,
    get_messages,
    get_ticket,
    save_document,
    get_documents
)
from backend.ingest import split_documents
from backend.vector_store import add_documents


# ==========================================
# PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

FRONTEND_DIR = BASE_DIR / "frontend"
UPLOAD_DIR = BASE_DIR / "data"

UPLOAD_DIR.mkdir(exist_ok=True)


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="NovaTech Real-Time AI Support System",
    version="1.0.0"
)


# ==========================================
# DATABASE AND AGENT INITIALIZATION
# ==========================================

init_db()

agent_router = AgentRouter()


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
async def health_check():

    return {
        "status": "running",
        "message": "AI Support System is working"
    }


# ==========================================
# 1. UPLOAD KNOWLEDGE DOCUMENT
# ==========================================

@app.post("/api/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".txt"):
        raise HTTPException(
            status_code=400,
            detail="Only TXT files are supported."
        )

    filename = Path(file.filename).name

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    try:
        text = content.decode("utf-8")

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="The file must use UTF-8 encoding."
        )

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="The uploaded file contains no text."
        )

    document = Document(
        page_content=text,
        metadata={"source": filename}
    )

    chunks = split_documents([document])

    try:
        stored_count = add_documents(chunks)

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Could not store document in Astra DB: {error}"
        )

    save_document(filename, stored_count)

    return {
        "message": "Document uploaded successfully",
        "filename": filename,
        "chunks_count": stored_count
    }


# ==========================================
# 2. LIST DOCUMENTS
# ==========================================

@app.get("/api/documents")
async def list_documents():

    return {
        "documents": get_documents()
    }


# ==========================================
# 3. GET TICKET DETAILS
# ==========================================

@app.get("/api/tickets/{ticket_id}")
async def ticket_details(ticket_id: str):

    ticket = get_ticket(ticket_id)

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found."
        )

    return ticket


# ==========================================
# 4. GET CONVERSATION HISTORY
# ==========================================

@app.get("/api/conversations/{session_id}/messages")
async def conversation_messages(session_id: str):

    return {
        "session_id": session_id,
        "messages": get_messages(session_id)
    }


# ==========================================
# EXTRACT TEXT FROM AI MESSAGE
# ==========================================

def extract_text(message):
    """Extract readable text from AI message chunks."""

    content = getattr(message, "content", "")

    if isinstance(content, str):
        return content

    if isinstance(content, list):

        parts = []

        for block in content:

            if isinstance(block, str):
                parts.append(block)

            elif isinstance(block, dict):

                if block.get("type") == "text":
                    parts.append(block.get("text", ""))

        return "".join(parts)

    return ""


# ==========================================
# STREAM AGENT RESPONSE
# ==========================================

async def stream_agent_response(agent, question):
    """Stream AI-generated text from a LangChain agent."""

    async for message, metadata in agent.astream(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        },
        stream_mode="messages"
    ):

        if not isinstance(message, AIMessageChunk):
            continue

        token = extract_text(message)

        if token:
            yield token


# ==========================================
# 5. REAL-TIME WEBSOCKET CHAT
# ==========================================

@app.websocket("/ws/chat/{session_id}")
async def websocket_chat(websocket: WebSocket, session_id: str):

    await websocket.accept()

    try:

        while True:

            question = await websocket.receive_text()

            if not question.strip():
                continue

            # Save user message
            save_message(
                session_id,
                "user",
                question
            )

            await websocket.send_json({
                "type": "status",
                "message": "Processing your question..."
            })

            try:

                # Route message to the correct agent
                category = agent_router.route_message(question)

                if category == "KNOWLEDGE":

                    selected_agent = agent_router.knowledge_agent

                elif category == "SUPPORT":

                    selected_agent = agent_router.support_agent

                else:

                    selected_agent = None

                full_response = ""

                # Stream Knowledge or Support Agent
                if selected_agent:

                    async for token in stream_agent_response(
                        selected_agent,
                        question
                    ):

                        full_response += token

                        await websocket.send_json({
                            "type": "token",
                            "content": token
                        })

                # Stream general response directly from Groq
                else:

                    prompt = f"""
                    You are NovaTech Customer Support.

                    Reply politely and briefly.
                    Do not invent company policies or ticket information.

                    Customer message:
                    {question}
                    """

                    async for chunk in agent_router.router_llm.astream(prompt):

                        if not isinstance(chunk, AIMessageChunk):
                            continue

                        token = extract_text(chunk)

                        if token:

                            full_response += token

                            await websocket.send_json({
                                "type": "token",
                                "content": token
                            })

                # Save completed AI response
                if full_response.strip():

                    save_message(
                        session_id,
                        "assistant",
                        full_response
                    )

                    await websocket.send_json({
                        "type": "done"
                    })

                else:

                    await websocket.send_json({
                        "type": "error",
                        "message": "The AI did not generate a response."
                    })

            except Exception as error:

                print("WebSocket processing error:", error)

                await websocket.send_json({
                    "type": "error",
                    "message": "Something went wrong while processing your message."
                })

    except WebSocketDisconnect:

        print(f"Session disconnected: {session_id}")


# ==========================================
# SERVE FRONTEND
# ==========================================

app.mount(
    "/",
    StaticFiles(
        directory=FRONTEND_DIR,
        html=True
    ),
    name="frontend"
)
