
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
)

from backend.db.database import SessionLocal
from backend.db.models import User, Conversation

from backend.services.conversation_service import (
    create_conversation,
    save_message,
)

from backend.agents.knowledge_agent import create_knowledge_agent
from backend.agents.complaint_agent import create_complaint_agent
from backend.agents.booking_agent import create_booking_agent

from backend.tools.knowledge_tool import search_university_knowledge

from backend.tools.complaint_tools import (
    create_complaint,
    get_complaint,
    update_complaint_status,
)

from backend.tools.booking_tools import (
    check_room_availability,
    create_room_booking,
)


router = APIRouter()


# EXACTLY 3 AGENTS

AGENTS = {
    "knowledge": create_knowledge_agent,
    "complaint": create_complaint_agent,
    "booking": create_booking_agent,
}


# EXACTLY 6 TOOLS

TOOLS = {
    "search_university_knowledge": search_university_knowledge,
    "create_complaint": create_complaint,
    "get_complaint": get_complaint,
    "update_complaint_status": update_complaint_status,
    "check_room_availability": check_room_availability,
    "create_room_booking": create_room_booking,
}


SYSTEM_PROMPT = """
You are an AI University Service Desk assistant.

You help students with:
1. University knowledge and policies.
2. Student complaints.
3. Room bookings.

Use the appropriate tools when needed.
Ask for missing information.
Never invent complaint or booking confirmations.
Only confirm actions after successful tool execution.
Keep answers clear and concise.

Use only the supplied university document information
when answering questions about university policies.
"""


def select_agent(message: str):

    text = message.lower()

    if any(word in text for word in [
        "complaint",
        "problem",
        "issue",
        "ticket",
        "repair",
        "broken"
    ]):
        return "complaint"

    if any(word in text for word in [
        "room",
        "booking",
        "reserve",
        "availability",
        "book"
    ]):
        return "booking"

    return "knowledge"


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


async def send_error(websocket: WebSocket, message: str):

    await websocket.send_json({
        "type": "error",
        "message": message
    })


@router.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):

    await websocket.accept()

    db = SessionLocal()
    conversation_id = None

    try:

        while True:

            data = await websocket.receive_json()

            if data.get("type") != "chat_message":
                continue

            message = data.get("message", "").strip()
            user_id = data.get("user_id")

            if not message or not user_id:

                await send_error(
                    websocket,
                    "Message and user_id are required."
                )
                continue

            if len(message) > 2000:

                await send_error(
                    websocket,
                    "Please keep your message under 2000 characters."
                )
                continue

            try:
                user_id = int(user_id)

            except (TypeError, ValueError):

                await send_error(
                    websocket,
                    "Invalid user ID."
                )
                continue

            user = db.query(User).filter(
                User.id == user_id,
                User.role == "student",
                User.is_active == True
            ).first()

            if not user:

                await send_error(
                    websocket,
                    "Student not found."
                )
                continue

            requested_conversation = data.get("conversation_id")

            if requested_conversation:

                try:
                    requested_conversation = int(
                        requested_conversation
                    )

                except (TypeError, ValueError):

                    await send_error(
                        websocket,
                        "Invalid conversation ID."
                    )
                    continue

                conversation = db.query(Conversation).filter_by(
                    id=requested_conversation,
                    user_id=user_id
                ).first()

                if not conversation:

                    await send_error(
                        websocket,
                        "Conversation not found."
                    )
                    continue

                conversation_id = conversation.id

            elif conversation_id is None:

                conversation = create_conversation(
                    db,
                    user_id,
                    "University Support Chat"
                )

                conversation_id = conversation.id

                await websocket.send_json({
                    "type": "conversation_created",
                    "conversation_id": conversation_id
                })

            save_message(
                db,
                conversation_id,
                "user",
                message
            )

            # SELECT AGENT

            agent_name = select_agent(message)

            agent = AGENTS[agent_name]()

            await websocket.send_json({
                "type": "agent_selected",
                "agent": agent_name
            })

            messages = [
                SystemMessage(content=SYSTEM_PROMPT),
                HumanMessage(content=message)
            ]

            full_response = ""

            # FIRST MODEL REQUEST

            print("Sending request to Groq...")
            print("Selected agent:", agent_name)

            response = await agent.ainvoke(messages)

            print("AI RESPONSE:", response)

            # TOOL EXECUTION

            if response.tool_calls:

                tool_results = []

                for tool_call in response.tool_calls:

                    tool_name = tool_call["name"]
                    tool_args = tool_call["args"]

                    print("Executing tool:", tool_name)

                    await websocket.send_json({
                        "type": "tool_started",
                        "tool": tool_name
                    })

                    if tool_name not in TOOLS:

                        result = "Unknown tool requested."

                    else:

                        try:

                            result = TOOLS[tool_name].invoke(
                                tool_args
                            )

                        except Exception as error:

                            print("TOOL ERROR:", repr(error))

                            result = (
                                "The requested operation "
                                "could not be completed."
                            )

                    result = str(result)[:2000]

                    tool_results.append(
                        f"Tool: {tool_name}\nResult: {result}"
                    )

                    await websocket.send_json({
                        "type": "tool_completed",
                        "tool": tool_name
                    })

                # FINAL RESPONSE USING UNBOUND MODEL

                final_model = agent.bound

                final_messages = [
                    SystemMessage(
                        content=(
                            SYSTEM_PROMPT
                            + "\nAnswer using the supplied tool results. "
                            + "Do not request or execute another tool."
                        )
                    ),
                    HumanMessage(
                        content=(
                            f"Student question: {message}\n\n"
                            "Tool results:\n"
                            + "\n\n".join(tool_results)
                        )
                    )
                ]

                print("Generating final response...")

                async for chunk in final_model.astream(
                    final_messages
                ):

                    token = extract_text(chunk.content)

                    if token:

                        full_response += token

                        await websocket.send_json({
                            "type": "token",
                            "content": token
                        })

            else:

                # DIRECT RESPONSE WITHOUT TOOL

                full_response = extract_text(
                    response.content
                )

                if full_response:

                    await websocket.send_json({
                        "type": "token",
                        "content": full_response
                    })

            # EMPTY RESPONSE CHECK

            if not full_response:

                full_response = (
                    "I could not generate a response. "
                    "Please try again."
                )

                await websocket.send_json({
                    "type": "token",
                    "content": full_response
                })

            # SAVE ASSISTANT RESPONSE

            save_message(
                db,
                conversation_id,
                "assistant",
                full_response
            )

            await websocket.send_json({
                "type": "completed",
                "conversation_id": conversation_id,
                "message": full_response
            })

    except WebSocketDisconnect:

        print("WebSocket disconnected.")

    except Exception as error:

        print("WEBSOCKET ERROR:", repr(error))

        try:

            await send_error(
                websocket,
                "Something went wrong. Please try again."
            )

        except Exception:
            pass

    finally:

        db.close()
