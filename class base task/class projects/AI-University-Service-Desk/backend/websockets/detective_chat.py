
import json
import os
import traceback
from uuid import uuid4

from dotenv import load_dotenv
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from langchain_groq import ChatGroq
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
)

from backend.db.database import SessionLocal
from backend.db.models import DetectiveChat, DetectiveMessage

from backend.tools.detective_tools import (
    EVIDENCE_ANALYST_TOOLS,
    INVESTIGATION_ASSISTANT_TOOLS,
)

load_dotenv()

router = APIRouter(tags=["Detective WebSocket"])


# AGENT PROMPTS

EVIDENCE_PROMPT = """
You are the Evidence Analyst in a fictional detective workspace.

Your responsibilities:
- Search evidence using search_evidence.
- Retrieve fictional person details using get_person_details.
- Work only with the selected case.
- Never invent evidence or mix information from different cases.
- Clearly distinguish verified evidence from assumptions.
- If evidence is unavailable, say so honestly.
- Keep answers clear and concise.
"""

INVESTIGATION_PROMPT = """
You are the Investigation Assistant in a fictional detective workspace.

Your responsibilities:
- Retrieve case timelines using get_case_timeline.
- Save investigation notes using save_investigation_note.
- Work only within the selected case and chat.
- Never invent facts or present assumptions as verified evidence.
- Confirm a note is saved only when the tool reports success.
- Keep answers clear and concise.
"""


# MODEL

def get_model(streaming=False):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing from .env"
        )

    return ChatGroq(
        model=os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        ),
        temperature=0,
        api_key=api_key,
        streaming=streaming,
    )


# AGENT SELECTION

def select_agent(message):

    text = message.lower()

    investigation_keywords = [
        "timeline",
        "chronology",
        "sequence",
        "save note",
        "investigation note",
        "events",
    ]

    if any(
        word in text
        for word in investigation_keywords
    ):
        return (
            "Investigation Assistant",
            INVESTIGATION_PROMPT,
            INVESTIGATION_ASSISTANT_TOOLS,
        )

    return (
        "Evidence Analyst",
        EVIDENCE_PROMPT,
        EVIDENCE_ANALYST_TOOLS,
    )


# CONTENT EXTRACTION

def extract_text(content):

    if isinstance(content, str):
        return content

    if isinstance(content, list):

        parts = []

        for block in content:

            if isinstance(block, dict):
                parts.append(block.get("text", ""))

            elif hasattr(block, "text"):
                parts.append(block.text)

        return "".join(parts)

    return ""


# WEBSOCKET ERROR HELPER

async def send_error(
    websocket,
    request_id,
    message
):

    await websocket.send_json({
        "event": "chat:error",
        "request_id": request_id,
        "message": message,
    })


# MAIN WEBSOCKET

@router.websocket("/ws/chats/{chat_id}")
async def detective_chat_socket(
    websocket: WebSocket,
    chat_id: str
):

    await websocket.accept()

    db = SessionLocal()
    current_request_id = None

    print("\nDetective WebSocket connected:", chat_id)

    try:

        # VERIFY CHAT

        chat = db.query(DetectiveChat).filter(
            DetectiveChat.id == chat_id
        ).first()

        if not chat:

            await send_error(
                websocket,
                None,
                "Chat not found."
            )

            await websocket.close()
            return

        case_id = chat.case_id

        # MESSAGE LOOP

        while True:

            data = await websocket.receive_json()

            if data.get("event") != "chat:send":
                continue

            user_text = data.get(
                "message",
                ""
            ).strip()

            current_request_id = str(uuid4())

            print("\n--------------------------------------")
            print("NEW DETECTIVE MESSAGE")
            print("CASE:", case_id)
            print("CHAT:", chat_id)
            print("REQUEST:", current_request_id)
            print("MESSAGE:", user_text)
            print("--------------------------------------")

            if not user_text:

                await send_error(
                    websocket,
                    current_request_id,
                    "Message cannot be empty."
                )

                continue

            # SAVE USER MESSAGE

            user_message = DetectiveMessage(
                chat_id=chat_id,
                role="user",
                content=user_text,
            )

            db.add(user_message)
            db.commit()

            # LOAD ISOLATED CHAT HISTORY

            history = db.query(
                DetectiveMessage
            ).filter(
                DetectiveMessage.chat_id == chat_id
            ).order_by(
                DetectiveMessage.created_at.asc()
            ).all()

            # SELECT AGENT

            agent_name, system_prompt, tools = select_agent(
                user_text
            )

            print("Selected agent:", agent_name)

            await websocket.send_json({
                "event": "agent:selected",
                "request_id": current_request_id,
                "agent": agent_name,
            })

            messages = [
                SystemMessage(
                    content=(
                        system_prompt
                        + f"\nSelected case ID: {case_id}"
                        + f"\nCurrent chat ID: {chat_id}"
                    )
                )
            ]

            for item in history[-20:]:

                if item.role == "user":

                    messages.append(
                        HumanMessage(
                            content=item.content
                        )
                    )

                elif item.role == "assistant":

                    messages.append(
                        AIMessage(
                            content=item.content
                        )
                    )

            # TOOL MAP

            tool_map = {
                tool.name: tool
                for tool in tools
            }

            # FIRST GROQ REQUEST

            print("Sending tool-selection request to Groq...")

            model = get_model()

            bound_model = model.bind_tools(tools)

            tool_response = await bound_model.ainvoke(
                messages
            )

            tool_calls = getattr(
                tool_response,
                "tool_calls",
                []
            )

            print(
                "Tool calls requested:",
                len(tool_calls)
            )

            tool_results = []

            # EXECUTE TOOLS

            for tool_call in tool_calls:

                tool_name = tool_call["name"]

                tool_args = dict(
                    tool_call.get("args", {})
                )

                print("Starting tool:", tool_name)

                if tool_name not in tool_map:

                    raise ValueError(
                        f"Unknown tool requested: {tool_name}"
                    )

                # Server-controlled identifiers

                tool_args["case_id"] = case_id

                if tool_name == "save_investigation_note":

                    tool_args["chat_id"] = chat_id

                await websocket.send_json({
                    "event": "tool:started",
                    "request_id": current_request_id,
                    "tool": tool_name,
                })

                # TOOL EXECUTION

                try:

                    result = tool_map[
                        tool_name
                    ].invoke(tool_args)

                except Exception as tool_error:

                    print(
                        "TOOL EXECUTION ERROR:",
                        repr(tool_error)
                    )

                    raise

                print(
                    "Tool completed:",
                    tool_name
                )

                tool_results.append({
                    "tool": tool_name,
                    "result": result,
                })

                await websocket.send_json({
                    "event": "tool:completed",
                    "request_id": current_request_id,
                    "tool": tool_name,
                    "result": result,
                })

            # PREPARE FINAL MODEL INPUT

            final_messages = list(messages)

            if tool_results:

                final_messages[0] = SystemMessage(
                    content=(
                        system_prompt
                        + f"\nSelected case ID: {case_id}"
                        + f"\nCurrent chat ID: {chat_id}"
                        + "\n\nActual tool results:\n"
                        + json.dumps(
                            tool_results,
                            default=str
                        )
                        + "\n\nUse only these results for factual claims. "
                        "Do not invent evidence. "
                        "Do not call tools again."
                    )
                )

            # DIRECT RESPONSE WITHOUT TOOLS
            # Reuse the first response if it contains no tool calls.

            if not tool_calls:

                full_response = extract_text(
                    tool_response.content
                )

                if full_response:

                    await websocket.send_json({
                        "event": "chat:token",
                        "request_id": current_request_id,
                        "token": full_response,
                    })

            else:

                # STREAM FINAL RESPONSE

                print("Starting final response streaming...")

                streaming_model = get_model(
                    streaming=True
                )

                full_response = ""

                async for chunk in streaming_model.astream(
                    final_messages
                ):

                    token = extract_text(
                        chunk.content
                    )

                    if not token:
                        continue

                    full_response += token

                    await websocket.send_json({
                        "event": "chat:token",
                        "request_id": current_request_id,
                        "token": token,
                    })

                print("Final streaming completed.")

            # EMPTY RESPONSE CHECK

            if not full_response:

                full_response = (
                    "I could not generate a response. "
                    "Please try again."
                )

                await websocket.send_json({
                    "event": "chat:token",
                    "request_id": current_request_id,
                    "token": full_response,
                })

            # SAVE ASSISTANT MESSAGE

            assistant_message = DetectiveMessage(
                chat_id=chat_id,
                role="assistant",
                content=full_response,
            )

            db.add(assistant_message)

            chat.updated_at = assistant_message.created_at

            db.commit()

            print("Assistant response saved successfully.")

            # COMPLETED EVENT

            await websocket.send_json({
                "event": "chat:completed",
                "request_id": current_request_id,
                "message": full_response,
            })

            print("Request completed:", current_request_id)

    except WebSocketDisconnect:

        print(
            "Detective WebSocket disconnected:",
            chat_id
        )

    except Exception as error:

        db.rollback()

        print("\n========== DETECTIVE WEBSOCKET ERROR ==========")
        print("ERROR TYPE:", type(error).__name__)
        print("ERROR DETAILS:", repr(error))
        traceback.print_exc()
        print("================================================\n")

        try:

            await send_error(
                websocket,
                current_request_id,
                str(error)
            )

        except Exception as send_error:

            print(
                "ERROR SENDING TO BROWSER:",
                repr(send_error)
            )

    finally:

        db.close()

        print(
            "Detective WebSocket session closed:",
            chat_id
        )

